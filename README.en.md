# MatrixHanzi Data

[Tiếng Việt](README.md) | [License](LICENSE.md) | [Credit](CREDIT.md) | [Corrections](CONTRIBUTING.md)

This private archive holds 31 Chinese study sets with Vietnamese and English explanations. These are project study materials, not official HSK or TOCFL exam lists or test papers. You can use text alone or add WebP illustrations and MP3 audio.

## Read v2026.12.13

On the build machine, open `dist/v2026.12.13/`. On GitHub, the project can access draft release assets under Releases. Drafts are not visible to everyone with read access. The Git source download does not contain media.

1. Download `text.zip`, `manifest.json` and `SHA256SUMS` into a folder named `v2026.12.13`. Compare each SHA-256 with `releases/v2026.12.13/SHA256SUMS` in a trusted copy of the repository. In PowerShell, run `Get-FileHash .\text.zip -Algorithm SHA256`.
2. To add media, download the other ZIPs in `sets[].requires` from `manifest.json`. For HSK 1, add `media-hsk1.zip` and `audio-shared.zip`. For every set, download all 33 ZIPs. Do not mix versions.
3. Extract the ZIPs to the same empty folder. Keep all subdirectories. Open `index/hsk1.jsonl` as UTF-8. Each line is one entry. Resolve `image` and `audio` relative to the extraction root. Do not guess an image if `image` is `null`.

Read an entry with Python in the extracted folder:

```python
import json
from pathlib import Path

with Path('index/hsk1.jsonl').open(encoding='utf8') as f:
    item = next(row for row in map(json.loads, f) if row['locale'] == 'en')
print(item['zh'], item['pinyin'], item['gloss'])
print(item['image'], item['audio'])
```

## Verify and import

Run the commands from the Git repository with Python 3.12 or later. No extra packages are required. Replace `dist/v2026.12.13` with the path to your download folder of the same name. Use a trusted Git checkout for the release. The importer checks the selected archives against the hashes in Git before importing them.

```sh
python tools/use.py dist/v2026.12.13 --text-only
python tools/use.py dist/v2026.12.13 --set hsk1 --extract out/hsk1 --sqlite out/hsk1.sqlite
python tools/use.py dist/v2026.12.13
```

The first command checks the text package and the two inventory files. The second extracts both languages and just the media used by HSK 1, and creates a SQLite database. The third verifies everything. Use `--text-only --sqlite out/text.sqlite` if you need a database with media paths but no media files. Existing output directories and databases are never overwritten.

```sql
SELECT zh, pinyin, gloss, image, audio FROM entries
WHERE set_id = 'hsk1' AND locale = 'en' ORDER BY line LIMIT 10;
```

## File and field guide

| Path | Contents |
| --- | --- |
| `raw/vi/`, `raw/en/` | All 62 original JSONL files, unchanged. Additional fields vary by kind and include examples, compounds and allusions. |
| `sources.tsv` | Set, language, filename, kind, script, actual row count and SHA-256. Counts in filenames may be out of date. |
| `index/<set>.jsonl` | Normalized entries, VI then EN. Use `set`, `locale` and `line` (starts at 1) to find the source row in this version. `input_id` is a string. |
| `media.jsonl` | One entry per path with archive, byte length, content SHA-256 and rights batch. The MP3 filename is a lookup key, not the file digest. |
| `catalog.json` | Catalog inside `text.zip`. The external `manifest.json` also includes the byte length and SHA-256 of `text.zip`. |

Each `id` is `set:locale:input_id:occurrence`. It is unique within this version. Do not pair languages by line, ID or picture. There are 145 groups of repeated English source IDs. `zh`, `pinyin` and `gloss` come from word fields, figurative idiom meanings or a sentence split on its first two `|` separators. One Vietnamese gloss is missing (`hsk3:vi:hsk3_000809:1`). Missing values stay `null`.

This version has 50,808 VI rows, 50,802 EN rows and 50,808 images. `image_status` is `direct` when ID and Chinese text agree. For 3,178 English entries the app uses another Vietnamese ID with matching Chinese text (`remapped`). The English index leaves `image` empty for 288 ambiguous rows (`ambiguous-id`) and 4 without a text match (`no-match`).

All entries link to a default `audio` file. There are 47,064 distinct default paths and 8 more when counting `alternate_audio` for other readings. Of 47,072 MP3s, 2,466 occur in multiple sets and are stored only in `audio-shared.zip`. There is no general audio coverage for examples or related words. File and path checks do not verify pronunciation, visual meaning, translation or level.

## Updates

Each release is a complete snapshot. Import a new version into a new directory and database. Compare set, language, source ID, text and pinyin before migrating user annotations. Review repeated and reordered entries manually. Keep the old snapshot for rollback. See `RELEASE.md` in the Git repository to build a new release.
