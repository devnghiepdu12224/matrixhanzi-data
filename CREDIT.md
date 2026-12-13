# Ghi công và nguồn / Credit and sources

Mẫu cho phần đã cấp phép, thay thông tin trong ngoặc. Giữ thông báo của từng bên cung cấp nếu có. Khi nguồn cụ thể có địa chỉ chia sẻ được, hãy dẫn tới đó. Không chia sẻ URL tải riêng tư hoặc đường dẫn tạm.

> MatrixHanzi Data v2026.12.13, [MatrixHanzi](https://www.matrixhanzi.online/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) đối với phần thuộc quyền dự án. Bộ [tên], mục [ID]. Thay đổi: [nội dung sửa hoặc không sửa].

Use this example for licensed contributions. Replace the bracketed text. Keep supplier notices and include a shareable source link where available. Do not share private or temporary download links.

> MatrixHanzi Data v2026.12.13, [MatrixHanzi](https://www.matrixhanzi.online/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for project-owned contributions. Set [name], entry [ID]. Changes: [describe edits or state unchanged].

## Kiểm tra theo lô trước khi phân phối

Trong bản này, `manifest.json` xác định các lô văn bản theo bộ và ngôn ngữ. `media.jsonl` xác định lô cho từng đường dẫn ảnh và âm. Cột số lượng đếm dòng văn bản hoặc tệp media riêng. Trạng thái chung là chưa xác minh toàn bộ quyền của bên khác. Việc gắn tên lô giúp tìm lại nguồn, không chứng minh quyền sở hữu.

| `batch` | Số lượng | Nguồn và ngoại lệ cần kiểm tra |
| --- | ---: | --- |
| `text-vi` | 50.808 | Bản Việt của dự án. Kiểm tra riêng danh sách gốc, ví dụ, lời giải thích, điển tích và bản dịch. Các dòng không có hồ sơ cấp phép riêng. |
| `text-en` | 50.802 | Bản Anh có công đoạn sửa thủ công và dùng AI. Đối chiếu cả nguồn ban đầu và quyền dịch. Không mặc định mọi dòng là bản dịch một đối một. |
| `webp` | 50.808 | Ảnh minh họa gắn với các bộ Việt. Xác minh đầu vào, tác giả, quyền dùng và điều khoản của công cụ tạo ảnh tại thời điểm tạo. |
| `ekho` | 870 | Đơn vị giọng Mandarin Yali qua Ekho. Thông báo GPLv2 của gói giọng không tự xác định điều kiện cho MP3. |
| `piper` | 46.196 | Đầu ra Piper `zh_CN-huayan-medium`. Thông tin quyền của dữ liệu huấn luyện chưa đủ để kết luận về phân phối lại. |
| `piper-exception` | 6 | Piper thay âm Yali thiếu cho `a5`, `g5`, `ge5`, `li5`, `na5`, `zhe5`. Đường dẫn vẫn chứa `ekho`. Kiểm tra theo giọng thực tế. |

Lưu xác nhận của người có thẩm quyền ở hồ sơ riêng, gồm lô, phiên bản, bằng chứng, ngoại lệ và ngày duyệt. Không đưa hợp đồng hoặc thông tin cá nhân vào gói tải. Khi chưa đủ căn cứ, không gộp phần đó vào một bản mở. Kho này không chứa mô hình, giọng nguồn, đề thi, giáo trình, phông chữ, nét chữ hay dữ liệu học tập cá nhân.

## Batch review before redistribution

Use `manifest.json` for each text batch and `media.jsonl` for each media path. Counts above refer to source rows or distinct files. The labels identify the input groups, not proof of ownership. Third party rights have not been cleared for entire batches.

* Check original lists, explanations, examples, allusions and translations for both `text-vi` and `text-en`. The English editing process included human and AI work. The rows do not contain individual rights records.
* For `webp`, verify authorship, inputs and tool terms at the time of creation.
* For `ekho`, check the Mandarin Yali voice terms. The voice package's GPLv2 notice does not by itself establish terms for MP3 output. For `piper`, check the output rights for `zh_CN-huayan-medium`. Training data permissions remain unclear. The six `piper-exception` syllables in the table used Piper despite their `ekho` paths.

Record batch, version, evidence, exceptions, reviewer and date privately. Exclude uncleared material from any future open release. Do not include agreements or personal details in downloads. No models, source voices, exams, textbooks, fonts, stroke data or private learner records are part of this archive.
