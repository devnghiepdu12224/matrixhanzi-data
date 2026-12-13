# MatrixHanzi Data

[Tiếng Việt](README.md) | [License](LICENSE.md) | [Credit](CREDIT.md) | [Corrections](CONTRIBUTING.md) | [Changelog](CHANGELOG.md) | [Security](SECURITY.md)

This public repository originates from [MatrixHanzi](https://www.matrixhanzi.online/) and holds 31 Chinese study sets with Vietnamese and English explanations. You can read the raw JSONL text files directly from Git or download WebP illustrations and MP3 audio packages from GitHub Releases. These are project study materials, not official HSK or TOCFL exam lists or test papers.

* **Dataset license (`raw/`, release packages):** [CC BY 4.0](LICENSE.md)
* **Tooling license (`tools/`):** [MIT License](tools/LICENSE)

## Quick start from Git

If you only need text data, clone this repository and read the JSONL files under `raw/vi/` or `raw/en/`. Verify dataset integrity with Python 3.12+ (no extra packages required):

```sh
python tools/records.py
```

Read the first HSK 1 English entry directly from the repository root:

```python
import json
from pathlib import Path

with Path('raw/en/hsk1_497_en.jsonl').open(encoding='utf8') as f:
    item = json.loads(next(f))
print(item['word'], item['pinyin'], item['meaning'])
```

## Download and read a release (v2026.12.13)

Prebuilt packages (`text.zip` and 32 media archives) are published under **Releases** in this GitHub repository. GitHub's default source code download does not include media ZIPs.

1. Download `text.zip`, `manifest.json` and `SHA256SUMS` from the release tag into a folder named after the version (for example `dist/v2026.12.13`). Compare each SHA-256 with `releases/v2026.12.13/SHA256SUMS` in this repository. In PowerShell, run `Get-FileHash .\text.zip -Algorithm SHA256`.
2. To add media, download the other ZIPs listed in `sets[].requires` inside `manifest.json`. For HSK 1, add `media-hsk1.zip` and `audio-shared.zip`. For every set, download all 33 ZIPs. Do not mix versions.
3. Extract the ZIPs to the same empty folder and keep all subdirectories. Open `index/hsk1.jsonl` as UTF-8. Each line is one entry. Resolve `image` and `audio` relative to the extraction root. Do not guess an image if `image` is `null`.

Read an entry from an extracted package with Python:

```python
import json
from pathlib import Path

with Path('index/hsk1.jsonl').open(encoding='utf8') as f:
    item = next(row for row in map(json.loads, f) if row['locale'] == 'en')
print(item['zh'], item['pinyin'], item['gloss'])
print(item['image'], item['audio'])
```

## Verify and import

Run the commands below from the Git repository root with Python 3.12 or later (no extra packages required). Replace `dist/v2026.12.13` with the path to your download folder of the same version name. The importer verifies the selected archives against the SHA-256 hashes committed in Git before importing them.

```sh
python tools/use.py dist/v2026.12.13 --text-only
python tools/use.py dist/v2026.12.13 --set hsk1 --extract out/hsk1 --sqlite out/hsk1.sqlite
python tools/use.py dist/v2026.12.13
```

The first command verifies the text package and inventory files. The second extracts both languages and only the media used by HSK 1, and builds a SQLite database. The third verifies the entire release. Use `--text-only --sqlite out/text.sqlite` if you need a database with media paths without extracting media files. Existing output directories and databases are never overwritten.

```sql
SELECT zh, pinyin, gloss, image, audio FROM entries
WHERE set_id = 'hsk1' AND locale = 'en' ORDER BY line LIMIT 10;
```

## File and field guide

| Path | Contents |
| --- | --- |
| `raw/vi/`, `raw/en/` | All 62 JSONL source files by set and locale. Additional fields vary by kind and include examples, compounds and allusions. |
| `sources.tsv` | Set, language, filename, kind, script, actual row count and SHA-256. Counts in filenames may be out of date. |
| `tools/` | Python tools for verification, packaging and SQLite import (MIT licensed). |
| `releases/<version>/` | `manifest.json` and `SHA256SUMS` pinned per release in Git. |
| `index/<set>.jsonl` | Normalized entries (inside `text.zip`), VI then EN. Use `set`, `locale` and `line` (1-based) to locate the source row in this version. `input_id` is a string. |
| `media.jsonl` | One entry per path with archive, byte length, content SHA-256 and batch label (inside `text.zip`). The MP3 filename is a lookup key, not the file digest. |
| `catalog.json` | Catalog inside `text.zip`. The external `manifest.json` also includes the byte length and SHA-256 of `text.zip`. |

Each `id` is `set:locale:input_id` (for example `hsk1:en:hsk1_000001`) and is unique within a release. Vietnamese and English rows share the same canonical `input_id` tied to the corresponding WebP image (zero duplicate IDs); pair VI and EN entries by `(set, input_id)` rather than `line` number (the English edition has 6 fewer rows). `zh`, `pinyin` and `gloss` come from word fields, figurative idiom meanings or a sentence split on its first two `|` separators. One Vietnamese gloss is missing (`hsk3:vi:hsk3_000809`). Missing values stay `null`.

The dataset has 50,808 VI rows, 50,802 EN rows and 50,808 WebP images. All 101,610 entries (both VI and EN) resolve directly (`image_status` is `direct`) to their WebP illustration (0 `remapped`, 0 `ambiguous-id`, 0 `no-match`). *(Note: the earlier `v2026.12.13` snapshot predates this ID cleanup; see [CHANGELOG.md](CHANGELOG.md).)*

All entries link to a default `audio` file. There are 47,064 distinct default paths and 8 more when counting `alternate_audio` for other readings. Of 47,072 MP3s, 2,466 occur in multiple sets and are stored only in `audio-shared.zip`. There is no general audio coverage for examples or related words. File and path checks do not verify pronunciation, visual meaning, translation or level.

## Updates

Each release is a complete snapshot. Import a new version into a new directory and database. Compare set, language, source ID, text and pinyin before migrating user annotations. Review repeated and reordered entries manually. Keep the old snapshot for rollback. See [RELEASE.md](RELEASE.md) to build a new release and [CHANGELOG.md](CHANGELOG.md) for version history.

## Origin and contact

* **Source project:** [MatrixHanzi](https://www.matrixhanzi.online/)
* **Contact email:** [matrixhanzi@gmail.com](mailto:matrixhanzi@gmail.com)
* **Data corrections and feedback:** see [CONTRIBUTING.md](CONTRIBUTING.md)
* **Security and rights notices:** see [SECURITY.md](SECURITY.md)
