"""Verify downloaded assets against Git. Optionally extract or import one set or all sets."""
import argparse
import json
import sqlite3
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile

from media import digest, notice_path, version_dir
from records import ROOT, require, sha


def check_release(folder, subset, text_only):
    version_dir(folder.name)
    pinned = ROOT/'releases'/folder.name
    for key in ('manifest.json', 'SHA256SUMS'):
        require((pinned/key).read_bytes() == (folder/key).read_bytes(), 'Metadata differs from Git: ' + key)
    manifest = json.loads((pinned/'manifest.json').read_bytes())
    require(manifest['version'] == folder.name and manifest['schema_version'] == 1, 'Unknown version')
    selected = [s for s in manifest['sets'] if subset is None or s['id'] == subset]
    require(selected, 'No such set in release')
    archives = {'text.zip': manifest['text_archive'], **manifest['media_archives']}
    needed = {'text.zip'} if text_only else {p for item in selected for p in item['requires']}
    sums = {line[66:]:line[:64] for line in (pinned/'SHA256SUMS').read_text('utf8').splitlines()}
    require(digest(folder/'manifest.json') == sums['manifest.json'], 'Manifest mismatch')
    for key in sorted(needed):
        actual = folder/key
        require(actual.is_file() and actual.stat().st_size == archives[key]['bytes'], 'Missing or wrong length: ' + key)
        require(digest(actual) == sums[key] == archives[key]['sha256'], 'Bad SHA-256: ' + key)
    return manifest, selected, needed


def save(dest, key, data):
    if dest is None:
        return
    parts = key.split('/')
    require(not any(p in ('', '.', '..') or ':' in p or '\\' in p for p in parts), 'Unsafe path')
    file = dest.joinpath(*parts)
    require(file.resolve().is_relative_to(dest), 'Path escapes target')
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open('xb') as f:
        f.write(data)


def read_checked(archive, meta):
    data = archive.read(meta['path'])
    require(len(data) == meta['bytes'] and sha(data) == meta['sha256'], meta['path'])
    return data


def load_text(archive, manifest, selected, dest, database):
    media = {}
    for line in read_checked(archive, manifest['media_index']).splitlines():
        item = json.loads(line)
        key = item['path']
        require(key not in media, 'Duplicate media path')
        media[key] = item
    for path in archive.namelist():
        if '/' not in path:
            save(dest, path, archive.read(path))
    used = defaultdict(set)
    seen = set()
    for group in selected:
        original = {}
        for locale, source in group['raw'].items():
            data = read_checked(archive, source)
            save(dest, source['path'], data)
            original[locale] = data.splitlines()
            require(len(original[locale]) == source['rows'], 'Wrong source count')
        index = read_checked(archive, group['index'])
        save(dest, group['index']['path'], index)
        lines = index.splitlines()
        require(len(lines) == group['index']['rows'] == sum(map(len, original.values())), 'Wrong index length')
        counts = {'vi':0, 'en':0}
        for line in lines:
            entry = json.loads(line)
            lang, n = entry['locale'], entry['line']
            counts[lang] += 1
            require(entry['set'] == group['id'] and n == counts[lang] and entry['id'] not in seen, 'Invalid row')
            seen.add(entry['id'])
            raw = original[lang][n-1].decode('utf8')
            require(str(json.loads(raw)['input_id']) == entry['input_id'], 'Invalid source link')
            keys = [entry['audio'], *entry['alternate_audio']]
            if entry['image'] is not None:
                keys.append(entry['image'])
            for key in keys:
                package = media[key]['zip']
                require(package in group['requires'], 'Missing dependency: ' + package)
                used[package].add(key)
            if database is not None:
                database.execute('INSERT INTO entries VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                                 (manifest['version'],entry['id'],group['id'],lang,n,entry['input_id'],
                                  entry['zh'],entry['pinyin'],entry['gloss'],entry['image'],entry['image_status'],
                                  entry['audio'],json.dumps(entry['alternate_audio']),raw))
    if len(selected) == len(manifest['sets']):
        require(sum(map(len,used.values())) == len(media), 'Unreferenced media')
    return media, used, len(seen)


def run(folder, subset=None, text_only=False, dest=None, db_path=None):
    manifest, selected, packages = check_release(folder, subset, text_only)
    require(db_path is None or not db_path.exists(), 'Choose a new database path')
    if dest is not None:
        dest.mkdir(parents=True, exist_ok=False)
        dest = dest.resolve(strict=True)
    db = None
    if db_path is not None:
        db_path.parent.mkdir(parents=True, exist_ok=True)
        db_path.touch(exist_ok=False)
        db = sqlite3.connect(db_path)
    try:
        if db is not None:
            db.execute('BEGIN')
            db.execute('''CREATE TABLE entries (
                version TEXT, id TEXT PRIMARY KEY, set_id TEXT, locale TEXT, line INTEGER,
                input_id TEXT, zh TEXT, pinyin TEXT, gloss TEXT, image TEXT, image_status TEXT,
                audio TEXT, alternate_audio TEXT, raw_json TEXT, UNIQUE(set_id, locale, line))''')
        with ZipFile(folder/'text.zip') as z:
            media, used, rows = load_text(z, manifest, selected, dest, db)
        count = 0
        for name in sorted(packages - {'text.zip'}):
            with ZipFile(folder/name) as archive:
                require(len(archive.namelist()) == manifest['media_archives'][name]['files']+1, name)
                notice = notice_path(name)
                save(dest, notice, archive.read(notice))
                for key in sorted(used[name]):
                    save(dest, key, read_checked(archive, media[key]))
                    count += 1
        if db is not None:
            db.commit()
    finally:
        if db is not None:
            db.close()
    print(manifest['version'], 'sets:',len(selected), 'entries:',rows, 'media verified:',count)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='Folder named for the version, e.g. dist/v2026.12.13')
    parser.add_argument('--set', dest='subset', help='One set ID, e.g. hsk1')
    parser.add_argument('--text-only', action='store_true', help='Do not require or extract media ZIPs')
    parser.add_argument('--extract', dest='dest', type=Path, help='New output folder')
    parser.add_argument('--sqlite', dest='db_path', type=Path, help='New SQLite file')
    run(**vars(parser.parse_args()))
