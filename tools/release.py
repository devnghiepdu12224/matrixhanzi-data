"""Create text.zip, manifest.json and SHA256SUMS after the media packages are complete."""
import argparse
import json
from collections import Counter, defaultdict
from zipfile import ZipFile

from media import check_media, digest, notice_path, plan, put, version_dir
from records import ROOT, collect, jsonl, raw_path, read_source, require, sha, sources

DOCS = ('README.md', 'README.en.md', 'LICENSE.md', 'CREDIT.md', 'NOTICE.md', 'CONTRIBUTING.md')


def pretty(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def describe(data):
    return {'bytes':len(data), 'sha256':sha(data)}


def describe_file(path):
    return {'bytes':path.stat().st_size, 'sha256':digest(path)}


def create(path, content):
    with path.open('xb') as f:
        f.write(content)


def finish(version, previous):
    folder = version_dir(version)
    if previous:
        version_dir(previous)
        require(version != previous and (ROOT/'releases'/previous/'manifest.json').is_file(), 'Invalid predecessor')
    groups = sources()
    indexes, ownership, batches, totals = collect(groups)
    packages = plan(ownership)
    require({p.name for p in folder.iterdir()} == packages.keys(), 'Expected only the new media ZIPs')
    files = {key:(ROOT/key).read_bytes() for key in (*DOCS,'sources.tsv')}
    assets, archives = [], {}
    depends = defaultdict(set)
    for name, paths in packages.items():
        zip_path = folder/name
        require(zip_path.resolve() == zip_path, name)
        with ZipFile(zip_path) as archive:
            require(archive.namelist() == [notice_path(name), *paths], 'Content mismatch: ' + name)
            require(archive.read(notice_path(name)) == files['NOTICE.md'], name)
            for key in paths:
                data = archive.read(key)
                check_media(key, data)
                assets.append({'path':key, 'zip':name, 'batch':batches[key], **describe(data)})
                for source in ownership[key]:
                    depends[source].add(name)
        archives[name] = {'files':len(paths), **describe_file(zip_path)}
    files['media.jsonl'] = jsonl(assets)
    catalog = {'version':version, 'schema_version':1, 'previous':previous, 'status':'private-review',
               'rights':{'notice':'LICENSE.md','credit':'CREDIT.md','owned_material':'CC-BY-4.0',
                         'third_party':'not-cleared-for-redistribution'},
               'totals':totals, 'media_by_batch':dict(Counter(batches.values())),
               'media_index':{'path':'media.jsonl', **describe(files['media.jsonl'])},
               'media_archives':archives, 'sets':[]}
    for name, pair in groups.items():
        key = f'index/{name}.jsonl'
        files[key] = indexes[name]
        raw = {}
        for lang in ('vi','en'):
            item = pair[lang]
            path = raw_path(item)
            files[path] = read_source(item)
            raw[lang] = {'path':path, 'batch':f'text-{lang}', 'rows':int(item['rows']), **describe(files[path])}
        catalog['sets'].append({'id':name, 'kind':pair['vi']['kind'], 'script':pair['vi']['script'],
                                'raw':raw, 'index':{'path':key, 'rows':files[key].count(b'\n'), **describe(files[key])},
                                'requires':['text.zip', *sorted(depends[name])]})
    files['catalog.json'] = pretty(catalog)
    with ZipFile(folder/'text.zip', 'x', allowZip64=False) as archive:
        for key in sorted(files):
            put(archive, key, files[key])
    with ZipFile(folder/'text.zip') as archive:
        require(archive.namelist() == sorted(files), 'Unexpected text package')
        for key in files:
            require(archive.read(key) == files[key], key)
    manifest = dict(catalog, text_archive={'path':'text.zip', **describe_file(folder/'text.zip')})
    create(folder/'manifest.json', pretty(manifest))
    sums = {name:value['sha256'] for name,value in archives.items()}
    sums['manifest.json'] = digest(folder/'manifest.json')
    sums['text.zip'] = manifest['text_archive']['sha256']
    create(folder/'SHA256SUMS', ''.join(f'{sums[k]}  {k}\n' for k in sorted(sums)).encode())
    pinned = ROOT/'releases'/version
    pinned.mkdir(parents=True, exist_ok=True)
    for key in ('manifest.json','SHA256SUMS'):
        data = (folder/key).read_bytes()
        if (pinned/key).exists():
            require(data == (pinned/key).read_bytes(), 'Release differs from Git: ' + key)
        else:
            create(pinned/key, data)
    print(version, totals, 'media batches:', catalog['media_by_batch'])
    print('Text archive:', manifest['text_archive'])
    print('Files:',len(sums)+1,'bytes:',sum(p.stat().st_size for p in folder.iterdir()))
    print('SHA256SUMS digest:', digest(folder/'SHA256SUMS'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version')
    parser.add_argument('--previous')
    args = parser.parse_args()
    finish(args.version, args.previous)
