# Ghi công và nguồn / Credit and sources

## Tiếng Việt

Mẫu ghi công cho dữ liệu sử dụng từ kho này (thay thông tin trong ngoặc vuông; giữ lại các thông báo nguồn liên quan nếu có và dẫn liên kết trực tiếp khi có URL chia sẻ được):

> MatrixHanzi Data v2026.12.13, [MatrixHanzi](https://www.matrixhanzi.online/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Bộ [tên], mục [ID]. Thay đổi: [nội dung sửa hoặc không sửa].

### Thành phần dữ liệu theo lô

Trong mỗi bản phát hành, `manifest.json` xác định các lô văn bản theo bộ và ngôn ngữ; `media.jsonl` xác định lô cho từng đường dẫn ảnh và âm thanh. Cột **Số lượng** đếm số dòng văn bản hoặc số tệp media riêng biệt.

| `batch` | Số lượng | Mô tả nguồn và ghi chú |
| --- | ---: | --- |
| `text-vi` | 50.808 | Dữ liệu tiếng Việt của dự án (từ vựng, ví dụ, giải nghĩa, điển tích và câu mẫu). |
| `text-en` | 50.802 | Dữ liệu tiếng Anh của dự án (biên tập thủ công kết hợp AI; không mặc định là bản dịch một đối một với bản Việt). |
| `webp` | 50.808 | Ảnh minh họa WebP gắn với các bộ tiếng Việt của dự án. |
| `ekho` | 870 | Âm thanh phát âm tạo qua Ekho (giọng Mandarin Yali). |
| `piper` | 46.196 | Âm thanh phát âm tạo qua Piper (`zh_CN-huayan-medium`). |
| `piper-exception` | 6 | 6 âm tiết dùng Piper thay cho đường dẫn `ekho` (`a5`, `g5`, `ge5`, `li5`, `na5`, `zhe5`). |

Kho dữ liệu này không chứa mô hình học máy, tệp giọng nguồn, đề thi, giáo trình, phông chữ, dữ liệu nét chữ hay hồ sơ học tập cá nhân. Không đưa hợp đồng hoặc thông tin cá nhân vào gói phát hành.

---

## English

Use the attribution example below when reusing data from this repository (replace the bracketed placeholders, keep supplier notices where applicable, and include a shareable source link if available):

> MatrixHanzi Data v2026.12.13, [MatrixHanzi](https://www.matrixhanzi.online/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Set [name], entry [ID]. Changes: [describe edits or state unchanged].

### Dataset batches

In each release, `manifest.json` identifies text batches by set and locale, and `media.jsonl` identifies the batch for each image and audio path. Counts refer to source rows or distinct media files.

| `batch` | Count | Source notes |
| --- | ---: | --- |
| `text-vi` | 50,808 | Vietnamese study content from the project (vocabulary, examples, explanations, allusions and sample sentences). |
| `text-en` | 50,802 | English study content from the project (manual editing combined with AI assistance; not always a 1:1 translation of Vietnamese rows). |
| `webp` | 50,808 | WebP illustrations linked to the Vietnamese sets. |
| `ekho` | 870 | Pronunciation audio generated via Ekho (Mandarin Yali voice). |
| `piper` | 46,196 | Pronunciation audio generated via Piper (`zh_CN-huayan-medium`). |
| `piper-exception` | 6 | Six syllables generated with Piper despite `ekho` paths (`a5`, `g5`, `ge5`, `li5`, `na5`, `zhe5`). |

No models, source voice recordings, exam papers, textbooks, fonts, stroke data or private learner records are included in this repository or its release archives. Do not include agreements or personal details in downloads or contributions.
