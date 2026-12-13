# MatrixHanzi Data

[English guide](README.en.md) | [Quyền sử dụng](LICENSE.md) | [Ghi công](CREDIT.md) | [Góp ý và sửa dữ liệu](CONTRIBUTING.md)

Kho riêng tư này lưu 31 bộ học tiếng Trung có giải nghĩa tiếng Việt và tiếng Anh. Bạn có thể đọc riêng văn bản hoặc dùng thêm ảnh WebP và âm thanh MP3. Đây là bộ học liệu của dự án, không phải đề thi hay danh sách chính thức của HSK hoặc TOCFL.

## Tải và đọc bản v2026.12.13

Các tệp nằm trong thư mục `dist/v2026.12.13/` trên máy đóng gói. Trên GitHub, chủ kho có thể lấy các tệp đính kèm của bản nháp trong Releases. Bản nháp không hiện với mọi người có quyền đọc. Nút tải mã nguồn Git không bao gồm media.

1. Để đọc văn bản, tải `text.zip`, `manifest.json` và `SHA256SUMS` vào cùng thư mục `v2026.12.13`. Kiểm tra SHA-256 theo bản đã lưu trong Git ở `releases/v2026.12.13/SHA256SUMS`. Trên PowerShell, dùng `Get-FileHash .\text.zip -Algorithm SHA256`.
2. Để học một bộ có ảnh và âm, xem `sets[].requires` trong `manifest.json`. Ví dụ, với HSK 1 hãy tải thêm `media-hsk1.zip` và `audio-shared.zip`. Nếu muốn đủ mọi bộ, tải cả 33 ZIP. Chỉ lấy các tệp cùng phiên bản.
3. Giải nén vào cùng một thư mục trống, giữ nguyên thư mục con. Mở `index/hsk1.jsonl` bằng trình đọc UTF-8. Mỗi dòng là một mục. Dùng `image` và `audio` tính từ thư mục vừa giải nén. Nếu `image` là `null`, không tự suy ảnh từ ID.

Ví dụ đọc mục đầu bằng Python trong thư mục đã giải nén:

```python
import json
from pathlib import Path

with Path('index/hsk1.jsonl').open(encoding='utf8') as f:
    item = json.loads(next(f))
print(item['zh'], item['pinyin'], item['gloss'])
print(item['image'], item['audio'])
```

## Kiểm tra và nhập dữ liệu

Các lệnh dưới đây chạy từ thư mục kho Git bằng Python 3.12 trở lên, không cần cài thư viện. Nếu bạn tải bản phát hành vào nơi khác, thay `dist/v2026.12.13` bằng đường dẫn đến thư mục cùng tên. Công cụ kiểm tra các tệp đã chọn theo SHA-256 lưu trong Git trước khi nhập. Hãy dùng bản Git đáng tin cậy đi cùng bản phát hành.

```sh
python tools/use.py dist/v2026.12.13 --text-only
python tools/use.py dist/v2026.12.13 --set hsk1 --extract out/hsk1 --sqlite out/hsk1.sqlite
python tools/use.py dist/v2026.12.13
```

Lệnh đầu chỉ cần bộ văn bản và hai tệp kiểm kê. Lệnh thứ hai đọc cả hai ngôn ngữ, chỉ giải nén media của HSK 1 và tạo cơ sở dữ liệu SQLite. Lệnh cuối kiểm toàn bộ. Nếu chỉ cần cơ sở dữ liệu, dùng `--text-only --sqlite out/text.sqlite`. Khi đó đường dẫn media vẫn có trong bảng nhưng không có tệp trên đĩa. Công cụ không ghi đè thư mục giải nén hay cơ sở dữ liệu cũ.

```sql
SELECT zh, pinyin, gloss, image, audio FROM entries
WHERE set_id = 'hsk1' AND locale = 'vi' ORDER BY line LIMIT 10;
```

## Cấu trúc và giới hạn

| Vị trí | Nội dung |
| --- | --- |
| `raw/vi/`, `raw/en/` | 62 JSONL gốc giữ nguyên byte, gồm cả ví dụ, từ ghép và điển tích nếu có. Mỗi bản có cấu trúc riêng. |
| `sources.tsv` | Tên bộ, ngôn ngữ giải nghĩa, tệp nguồn, loại, hệ chữ, số dòng thực và SHA-256. Số trong tên tệp có thể cũ. |
| `index/<set>.jsonl` | Bảng tra chuẩn hóa, các dòng VI trước EN. Trường `set`, `locale`, `line` (từ 1) chỉ về dòng gốc trong đúng bản phát hành. `input_id` được biểu diễn bằng chuỗi. |
| `media.jsonl` | Mỗi đường dẫn có một ZIP chứa tệp, số byte, SHA-256 nội dung và lô quyền `batch`. Tên MP3 là khóa tra, không phải SHA-256 nội dung. |
| `catalog.json` | Mục lục trong `text.zip`. `manifest.json` nằm ngoài ZIP và bổ sung kích thước cùng SHA-256 của `text.zip`. |

`id` có dạng `bộ:ngôn_ngữ:input_id:lần_xuất_hiện`. Khóa chỉ bảo đảm duy nhất trong phiên bản đó. Không ghép VI với EN theo số dòng, ID hoặc ảnh. Dữ liệu có 145 nhóm ID Anh bị lặp. Trường `zh`, `pinyin`, `gloss` lấy từ từ vựng, nghĩa bóng thành ngữ, hoặc ba phần của câu khi tách tối đa hai dấu `|`. Một dòng VI thiếu nghĩa (`hsk3:vi:hsk3_000809:1`). Giá trị `null` giữ nguyên chỗ thiếu.

Bản đầu có 50.808 dòng VI, 50.802 dòng EN và 50.808 ảnh. `image_status` là `direct` nếu ID và chữ khớp hoặc `remapped` nếu ứng dụng dùng ảnh của ID Việt khác có cùng chữ (3.178 dòng). Trong bản Anh, 288 dòng có ID mơ hồ (`ambiguous-id`) và 4 dòng không khớp chữ (`no-match`) không có liên kết ảnh.

Mỗi dòng có `audio` cho mục chính. Có 47.064 đường dẫn mặc định, thêm 8 đường dẫn khi tính `alternate_audio` cho các cách đọc khác. Trong 47.072 MP3 có 2.466 tệp dùng ở nhiều bộ và chỉ lưu trong `audio-shared.zip`. Không có cam kết âm cho ví dụ hoặc từ liên quan. Kiểm tra tệp và khóa không chứng minh phát âm, hình, bản dịch hoặc phân cấp đều đúng.

## Cập nhật

Mỗi bản chứa toàn bộ dữ liệu. Giữ nguyên bản cũ, nhập bản mới sang thư mục và SQLite khác, rồi đối chiếu theo bộ, ngôn ngữ, ID, chữ và cách đọc. Kiểm tra riêng mục lặp hoặc đổi thứ tự trước khi chuyển dữ liệu cá nhân. Không ghi đè ghi chú học tập. Có thể quay lại bằng cách trỏ ứng dụng về bản cũ. Xem `RELEASE.md` trong kho Git để tạo bản mới.
