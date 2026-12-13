"""Read only reviewed sources. Derive runtime media references without the application."""
import csv
import hashlib
import io
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'sources.tsv'
FIELDS = set('''input_id examples components compound_words sentence style topic pattern usage
    hsk_level tocfl_level pinyin word part_of_speech mnemonic meaning idiom usage_frequency
    category literal_meaning figurative_meaning usage_tip allusion related_idioms
    vietnamese_equivalent english_equivalent'''.split())
NESTED = set('zh pinyin vi en idiom relation_type vietnamese_meaning english_meaning'.split())
SYLLABLES = re.compile(r'[A-Za-zÀ-ǜǰǦǧḿḾṁüÜêÊ\u0300-\u036f:]+[1-5]?')
TONE = {'\u0304':'1', '\u0301':'2', '\u030c':'3', '\u0300':'4'}
# Observed exception symbols in the production voice inventory, not all used by these sets.
PIPER_EXCEPTIONS = set('''a3 a4 a5 da5 den4 e5 g5 ge5 hng5 huo5 jia5 jie5 li5 lou5 lu5
    luo5 m2 m4 n2 na5 ng2 ng3 ng4 po5 qu5 shang5 shi5 suo5 xu5 yo5 zha5 zhe5'''.split())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def jsonl(items):
    return ''.join(json.dumps(x, ensure_ascii=False, separators=(',', ':'), allow_nan=False) + '\n'
                   for x in items).encode('utf8')


def clean(value):
    require(isinstance(value, str) or value is None, 'Expected text or null')
    return (value or '').strip()


def fields(row, kind):
    require(not row.keys() - FIELDS, 'Unexpected source field')
    for key, value in row.items():
        if key in ('examples', 'compound_words', 'related_idioms'):
            require(isinstance(value, list), 'Expected a list')
            for item in value:
                if not isinstance(item, str):
                    require(isinstance(item, dict) and not item.keys() - NESTED and
                            all(v is None or isinstance(v, str) for v in item.values()), 'Unexpected nested data')
        else:
            require(not isinstance(value, (dict, list)), 'Unexpected object or list')
    require(re.fullmatch('[a-zA-Z0-9_]+', str(row['input_id'])), 'Invalid source ID')
    if kind == 'sentence':
        zh, py, gloss = row['sentence'].split('|', 2)
    else:
        zh = row['word' if kind == 'vocabulary' else 'idiom']
        py = row['pinyin']
        gloss = row.get('meaning' if kind == 'vocabulary' else 'figurative_meaning')
    require(clean(zh) and clean(py), 'Missing Chinese text or pinyin')
    return clean(zh), clean(py), clean(gloss) or None


def numbered(pinyin):
    for token in SYLLABLES.findall(unicodedata.normalize('NFC', pinyin)):
        text = token.lower().replace('u:', 'v')
        explicit = text[-1] in '12345'
        tone = text[-1] if explicit else '5'
        letters = ''
        for ch in unicodedata.normalize('NFD', text[:-1] if explicit else text):
            if ch in TONE and not explicit:
                tone = TONE[ch]
            elif ch == '\u0308' and letters.endswith('u'):
                letters = letters[:-1] + 'v'
            elif not '\u0300' <= ch <= '\u036f':
                letters += ch
        yield letters + tone


def sound_paths(zh, py):
    text = unicodedata.normalize('NFC', zh)
    single = len(text) == 1
    source = 'ekho' if single else 'piper'
    for value in (numbered(py) if single else [text]):
        digest = sha((source + '\0' + value).encode())
        batch = 'piper-exception' if single and value in PIPER_EXCEPTIONS else source
        yield f'audio/v1/{source}/{digest[:2]}/{digest}.mp3', batch


def image_path(name, stem, ident):
    if re.fullmatch(r'hsk[1-6]_[0-9]+', ident):
        folder = 'hsk_visual_anh'
    elif name == 'idioms':
        folder = 'idioms_3008_anh'
        if ident.isdecimal():
            ident = 'idioms_3008_' + ident.zfill(6)
    else:
        folder = 'sentence_sc_hsk2_anh' if name == 'sentence-sc-hsk2' else stem + '_anh'
        if not ident.startswith(stem + '_'):
            ident = stem + '_' + ident
    return f'webp/{folder}/{ident}.webp'


def sources():
    groups = {}
    names = set()
    with LOCK.open(encoding='utf8', newline='') as f:
        for item in csv.DictReader(f, delimiter='\t'):
            name, lang, filename = item['set'], item['loc'], item['file']
            require(re.fullmatch('[a-z0-9-]+', name) and lang in ('vi', 'en'), 'Invalid source')
            require(re.fullmatch(r'[a-z0-9_]+\.jsonl', filename) and filename not in names, filename)
            require(item['kind'] in ('sentence','vocabulary','idiom') and
                    item['script'] in ('simplified','traditional'), filename)
            pair = groups.setdefault(name, {})
            require(lang not in pair, 'Duplicate locale')
            pair[lang] = item
            names.add(filename)
    require(len(groups) == 31 and len(names) == 62, 'Expected 31 bilingual sets')
    for pair in groups.values():
        vi, en = pair['vi'], pair['en']
        require(en['file'] == vi['file'][:-6] + '_en.jsonl' and
                all(vi[k] == en[k] for k in ('kind','script')), vi['set'])
    return groups


def raw_path(item):
    return 'raw/' + item['loc'] + '/' + item['file']


def read_source(item, refresh=False):
    key = raw_path(item)
    path = ROOT / key
    require(path.resolve() == path and path.is_file(), key)
    raw = path.read_bytes()
    require(raw.endswith(b'\n') and not raw.startswith(b'\xef\xbb\xbf'), key)
    require(not re.search(rb'(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_\w{20,}|sk-[a-zA-Z0-9]{32}|AKIA[A-Z0-9]{16}|https?://[^/\s]*:[^/\s]*@)', raw), 'Inspect sensitive data: ' + key)
    if not refresh:
        require(sha(raw) == item['sha256'] and raw.count(b'\n') == int(item['rows']), 'Source changed: ' + key)
    return raw


def index(pair, contents):
    """Keep occurrences, including repeated English IDs. Join only as the image resolver does."""
    name = pair['vi']['set']
    stem = pair['vi']['file'][:-6]
    vi_id, vi_zh = {}, {}
    for lang in ('vi', 'en'):
        ids = defaultdict(set)
        rows = []
        for line in contents[lang].splitlines():
            row = json.loads(line.decode('utf8'))
            zh, py, gloss = fields(row, pair[lang]['kind'])
            ident = str(row['input_id'])
            ids[ident].add(zh)
            rows.append((ident, zh, py, gloss))
            if lang == 'vi':
                require(ident not in vi_id, 'Duplicate Vietnamese ID')
                vi_id[ident] = zh
                vi_zh.setdefault(zh, ident)
        seen = Counter()
        for line, (ident, zh, py, gloss) in enumerate(rows, 1):
            seen[ident] += 1
            target = ident if vi_id.get(ident) == zh else vi_zh.get(zh)
            state = 'direct' if target == ident else 'remapped'
            if len(ids[ident]) > 1:
                state, target = 'ambiguous-id', None
            elif target is None:
                state = 'no-match'
            paths = list(sound_paths(zh, py))
            require(paths, f'No audio lookup: {name} {lang} {line}')
            yield {'id': f'{name}:{lang}:{ident}:{seen[ident]}', 'set': name, 'locale': lang,
                   'line': line, 'input_id': ident, 'zh': zh, 'pinyin': py, 'gloss': gloss,
                   'image': image_path(name, stem, target) if target else None,
                   'image_status': state, 'audio': paths[0][0],
                   'alternate_audio': [p for p, _ in paths[1:]]}, paths


def collect(groups):
    ownership, batches = defaultdict(set), {}
    indexes, totals, main = {}, Counter(), set()
    for name, pair in groups.items():
        content = {lang: read_source(item) for lang, item in pair.items()}
        rows = []
        for entry, sounds in index(pair, content):
            rows.append(entry)
            totals[entry['locale']] += 1
            totals[entry['image_status']] += 1
            totals['missing_gloss'] += int(not entry['gloss'])
            totals['audio_references'] += len(sounds)
            main.add(entry['audio'])
            media = sounds + ([(entry['image'], 'webp')] if entry['image'] else [])
            for path, batch in media:
                require(batches.setdefault(path, batch) == batch, path)
                ownership[path].add(name)
        indexes[name] = jsonl(rows)
    totals['main_mp3'] = len(main)
    totals['webp'] = sum(k.startswith('webp/') for k in ownership)
    totals['all_mp3'] = len(ownership) - totals['webp']
    require(totals['webp'] == totals['vi'], 'Multiple Vietnamese rows use the same image')
    return indexes, ownership, batches, dict(totals)


def refresh_lock(groups):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=next(iter(groups.values()))['vi'].keys(), delimiter='\t', lineterminator='\n')
    writer.writeheader()
    for pair in groups.values():
        contents = {}
        for lang in ('vi','en'):
            item = pair[lang]
            data = contents[lang] = read_source(item, refresh=True)
            writer.writerow(dict(item, rows=data.count(b'\n'), sha256=sha(data)))
        for _ in index(pair, contents):
            pass
    LOCK.write_bytes(buf.getvalue().encode())


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--refresh-lock', action='store_true', help='Update reviewed row counts and SHA-256 values')
    if parser.parse_args().refresh_lock:
        refresh_lock(sources())
    indexes, owners, batches, totals = collect(sources())
    print(totals, Counter(batches.values()), 'shared', sum(len(v)>1 for v in owners.values()))
