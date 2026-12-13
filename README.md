# MatrixHanzi Data

[English guide](README.en.md) | [Giấy phép](LICENSE.md) | [Ghi công](CREDIT.md) | [Góp ý và sửa dữ liệu](CONTRIBUTING.md) | [Lịch sử phiên bản](CHANGELOG.md) | [Bảo mật](SECURITY.md)

Kho dữ liệu công khai này xuất phát từ dự án [MatrixHanzi](https://www.matrixhanzi.online/), lưu 31 bộ học tiếng Trung có giải nghĩa tiếng Việt và tiếng Anh. Bạn có thể đọc trực tiếp các tệp văn bản trong Git hoặc tải thêm gói ảnh WebP và âm thanh MP3 từ GitHub Releases. Đây là bộ học liệu của dự án, không phải đề thi hay danh sách chính thức của HSK hoặc TOCFL.

* **Giấy phép dữ liệu (`raw/`, gói phát hành):** [CC BY 4.0](LICENSE.md)
* **Giấy phép mã công cụ (`tools/`):** [MIT License](tools/LICENSE)

## Đọc nhanh từ kho Git

Khi chỉ cần dữ liệu văn bản, bạn có thể clone kho Git và đọc thẳng các tệp JSONL trong `raw/vi/` hoặc `raw/en/`, đồng thời chạy kiểm tra toàn vẹn bằng Python 3.12+ (không cần cài thư viện ngoài):

```sh
python tools/records.py
```

Ví dụ đọc mục đầu của HSK 1 bằng Python từ gốc kho Git:

```python
import json
from pathlib import Path

with Path('raw/vi/hsk1_497.jsonl').open(encoding='utf8') as f:
    item = json.loads(next(f))
print(item['word'], item['pinyin'], item['meaning'])
```

## Tải và đọc bản phát hành (v2026.12.13)

Các gói đóng gói sẵn (`text.zip` và 32 gói media) được phát hành tại mục **Releases** của kho GitHub này. Nút tải mã nguồn (`Source code`) mặc định của GitHub không bao gồm các tệp ZIP media.

1. Để đọc văn bản đã lập chỉ mục, tải `text.zip`, `manifest.json` và `SHA256SUMS` từ đúng thẻ phiên bản trong Releases vào cùng một thư mục mang tên phiên bản (ví dụ `dist/v2026.12.13`). Kiểm tra SHA-256 theo bản đã lưu trong Git ở `releases/v2026.12.13/SHA256SUMS`. Trên PowerShell, dùng `Get-FileHash .\text.zip -Algorithm SHA256`.
2. Để học một bộ có ảnh và âm, xem `sets[].requires` trong `manifest.json`. Ví dụ, với HSK 1 hãy tải thêm `media-hsk1.zip` và `audio-shared.zip`. Nếu muốn đủ mọi bộ, tải cả 33 ZIP. Chỉ dùng các tệp cùng một phiên bản.
3. Giải nén vào cùng một thư mục trống, giữ nguyên cấu trúc thư mục con. Mở `index/hsk1.jsonl` bằng trình đọc UTF-8. Mỗi dòng là một mục. Dùng `image` và `audio` tính từ thư mục vừa giải nén. Nếu `image` là `null`, không tự suy ảnh từ ID.

Ví dụ đọc mục đầu từ gói đã giải nén bằng Python:

```python
import json
from pathlib import Path

with Path('index/hsk1.jsonl').open(encoding='utf8') as f:
    item = json.loads(next(f))
print(item['zh'], item['pinyin'], item['gloss'])
print(item['image'], item['audio'])
```

## Kiểm tra và nhập dữ liệu

Các lệnh dưới đây chạy từ thư mục kho Git bằng Python 3.12 trở lên, không cần cài thư viện ngoài. Nếu bạn tải bản phát hành vào một thư mục khác, thay `dist/v2026.12.13` bằng đường dẫn đến thư mục cùng tên phiên bản. Công cụ kiểm tra các tệp đã chọn theo SHA-256 lưu trong Git trước khi nhập.

```sh
python tools/use.py dist/v2026.12.13 --text-only
python tools/use.py dist/v2026.12.13 --set hsk1 --extract out/hsk1 --sqlite out/hsk1.sqlite
python tools/use.py dist/v2026.12.13
```

Lệnh đầu chỉ cần gói văn bản và hai tệp kiểm kê. Lệnh thứ hai đọc cả hai ngôn ngữ, chỉ giải nén media của HSK 1 và tạo cơ sở dữ liệu SQLite. Lệnh cuối kiểm tra toàn bộ gói phát hành. Nếu chỉ cần cơ sở dữ liệu, dùng `--text-only --sqlite out/text.sqlite` (khi đó đường dẫn media vẫn có trong bảng nhưng không giải nén tệp ra đĩa). Công cụ không ghi đè thư mục giải nén hay cơ sở dữ liệu cũ.

```sql
SELECT zh, pinyin, gloss, image, audio FROM entries
WHERE set_id = 'hsk1' AND locale = 'vi' ORDER BY line LIMIT 10;
```

## Cấu trúc và giới hạn

| Vị trí | Nội dung |
| --- | --- |
| `raw/vi/`, `raw/en/` | 62 tệp JSONL gốc theo từng bộ và ngôn ngữ, gồm cả ví dụ, từ ghép và điển tích nếu có. Mỗi bản có cấu trúc riêng. |
| `sources.tsv` | Tên bộ, ngôn ngữ giải nghĩa, tệp nguồn, loại, hệ chữ, số dòng thực và SHA-256. Số trong tên tệp có thể cũ. |
| `tools/` | Bộ công cụ Python kiểm chứng, đóng gói và nhập SQLite (giấy phép MIT). |
| `releases/<version>/` | `manifest.json` và `SHA256SUMS` neo theo từng phiên bản phát hành trong Git. |
| `index/<set>.jsonl` | Bảng tra chuẩn hóa (trong `text.zip`), các dòng VI trước EN. `set`, `locale`, `line` (từ 1) trỏ về dòng gốc trong đúng phiên bản. `input_id` là chuỗi. |
| `media.jsonl` | Mỗi đường dẫn có một ZIP chứa tệp, số byte, SHA-256 nội dung và lô `batch` (trong `text.zip`). Tên MP3 là khóa tra, không phải SHA-256 nội dung. |
| `catalog.json` | Mục lục trong `text.zip`. `manifest.json` nằm ngoài ZIP và bổ sung kích thước cùng SHA-256 của `text.zip`. |

`id` có dạng `bộ:ngôn_ngữ:input_id` (ví dụ `hsk1:vi:hsk1_000001`), duy nhất trong toàn bộ phiên bản. Mỗi mục trong `raw/vi/` và `raw/en/` dùng chung `input_id` chuẩn gắn với ảnh WebP tương ứng (`0` ID trùng lặp); khi ghép VI với EN, đối chiếu theo `(set, input_id)` thay vì số dòng `line` (vì bản Anh ít hơn bản Việt 6 dòng). Trường `zh`, `pinyin`, `gloss` lấy từ từ vựng, nghĩa bóng thành ngữ, hoặc ba phần của câu khi tách tối đa hai dấu `|`. Một dòng VI thiếu nghĩa (`hsk3:vi:hsk3_000809`). Giá trị `null` giữ nguyên chỗ thiếu.

Bộ dữ liệu hiện có 50.808 dòng VI, 50.802 dòng EN và 50.808 ảnh WebP. Toàn bộ 101.610 mục (cả VI và EN) đều liên kết trực tiếp (`image_status` là `direct`) tới đúng tệp ảnh WebP tương ứng (0 `remapped`, 0 `ambiguous-id`, 0 `no-match`). *(Lưu ý: bản chụp đầu `v2026.12.13` trước đó còn chứa các ID Anh cũ chưa chuẩn hóa; xem [CHANGELOG.md](CHANGELOG.md).)*

Mỗi dòng có `audio` cho mục chính. Có 47.064 đường dẫn mặc định, thêm 8 đường dẫn khi tính `alternate_audio` cho các cách đọc khác. Trong 47.072 MP3 có 2.466 tệp dùng ở nhiều bộ và chỉ lưu trong `audio-shared.zip`. Không có cam kết âm cho ví dụ hoặc từ liên quan. Kiểm tra tệp và khóa không chứng minh phát âm, hình, bản dịch hoặc phân cấp đều đúng.

## Cập nhật

Mỗi bản phát hành chứa toàn bộ dữ liệu tại thời điểm đó. Giữ nguyên bản cũ, nhập bản mới sang thư mục và SQLite khác, rồi đối chiếu theo bộ, ngôn ngữ, ID, chữ và cách đọc. Kiểm tra riêng mục lặp hoặc đổi thứ tự trước khi chuyển dữ liệu cá nhân. Không ghi đè ghi chú học tập. Có thể quay lại bằng cách trỏ ứng dụng về bản cũ. Xem [RELEASE.md](RELEASE.md) để tạo bản mới và [CHANGELOG.md](CHANGELOG.md) để theo dõi thay đổi.

## Nguồn gốc và liên hệ

* **Dự án gốc:** [MatrixHanzi](https://www.matrixhanzi.online/)
* **Email liên hệ:** [matrixhanzi@gmail.com](mailto:matrixhanzi@gmail.com)
* **Góp ý và sửa dữ liệu:** xem [CONTRIBUTING.md](CONTRIBUTING.md)
* **Báo cáo sự cố / bản quyền:** xem [SECURITY.md](SECURITY.md)
