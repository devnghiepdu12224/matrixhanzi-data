"""Build a new version. Never overwrite a previous set of media archives."""
import argparse
import hashlib
import re
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

from records import ROOT, collect, require, sources


def version_dir(version):
    require(re.fullmatch(r'v\d+(?:\.\d+){2,3}', version), 'Expected vYYYY.MM.DD or vYYYY.MM.DD.N')
    return ROOT / 'dist' / version


def plan(owners):
    result = defaultdict(list)
    for key in sorted(owners):
        names = owners[key]
        if len(names) > 1:
            require(key.startswith('audio/'), key)
            result['audio-shared.zip'].append(key)
        else:
            result[f'media-{next(iter(names))}.zip'].append(key)
    return dict(sorted(result.items()))


def put(z, key, data, compress=True):
    entry = ZipInfo(key, date_time=(1980, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    z.writestr(entry, data, compress_type=ZIP_DEFLATED if compress else ZIP_STORED, compresslevel=6 if compress else None)


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def notice_path(archive):
    return 'notices/' + archive[:-4] + '.md'


def check_media(key, data):
    if key.startswith('webp/'):
        require(data[:4] == b'RIFF' and data[8:12] == b'WEBP' and
                int.from_bytes(data[4:8], 'little') + 8 == len(data), 'Invalid WebP: ' + key)
    else:
        require(len(data) > 250 and (data[:3] == b'ID3' or data[0] == 255 and data[1] & 224 == 224),
                'Invalid MP3 header: ' + key)


@lru_cache(maxsize=None)
def checked_directory(path):
    require(path.resolve(strict=True) == path and path.is_dir(), 'Unexpected media directory')
    return path


def pack(output, webp, audio):
    _, owners, _, totals = collect(sources())
    print(totals, flush=True)
    output.mkdir(parents=True, exist_ok=False)
    notice = (ROOT / 'NOTICE.md').read_bytes()
    for name, paths in plan(owners).items():
        dest = output / name
        with ZipFile(dest, 'x', allowZip64=False) as z:
            put(z, notice_path(name), notice)
            for key in paths:
                origin = webp / key[5:] if key.startswith('webp/') else audio / key[9:]
                checked_directory(origin.parent)
                require(origin.is_file() and not origin.is_symlink(), 'Missing or linked source: ' + key)
                data = origin.read_bytes()
                check_media(key, data)
                put(z, key, data, compress=False)
        require(dest.stat().st_size < 2**31, 'Exceeds release asset limit')
        print(name, len(paths), dest.stat().st_size, digest(dest), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version')
    parser.add_argument('--webp', type=Path, required=True, help='Directory containing the image folders')
    parser.add_argument('--audio', type=Path, required=True, help='Directory containing ekho/ and piper/')
    args = parser.parse_args()
    pack(version_dir(args.version), args.webp.resolve(strict=True), args.audio.resolve(strict=True))
