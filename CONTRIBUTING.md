# Hướng dẫn sửa và góp ý dữ liệu qua Git / Git contribution and correction guide

## Tiếng Việt

Mọi đề xuất sửa, góp ý dữ liệu và chỉnh sửa trực tiếp đều thực hiện qua kho GitHub này (Issue hoặc Pull Request). Với vấn đề nhạy cảm hoặc khiếu nại bản quyền/quyền riêng tư cần trao đổi trực tiếp, xem [SECURITY.md](SECURITY.md).

### 1. Đề xuất sửa hoặc góp ý qua GitHub Issue

Khi phát hiện lỗi nhưng chưa sửa trực tiếp, hãy mở một Issue trong kho (chọn mẫu **Đề xuất sửa / góp ý dữ liệu**) hoặc điền đầy đủ thông tin theo mẫu sau:

```text
Phiên bản, bộ, ngôn ngữ, ID và dòng:
Trường hoặc đường dẫn ảnh/âm:
Hiện tại, đề xuất, lý do và nguồn đối chiếu:
Tác giả, quyền sử dụng, cách ghi công, có dùng AI không:
```

* **Văn bản (chữ Hán, pinyin, nghĩa, ví dụ, điển tích):** nêu giá trị hiện tại, nội dung đề xuất sửa, lý do và nguồn đối chiếu.
* **Ảnh:** nêu đường dẫn ảnh và mô tả chi tiết chỗ sai.
* **Âm thanh:** nêu chữ Hán, pinyin, cách đọc dự kiến, đường dẫn tệp âm và mốc thời gian nếu có. Không gửi giọng người khác khi chưa được đồng ý.
* **Khiếu nại quyền:** mở Issue (hoặc gửi email theo [SECURITY.md](SECURITY.md)) nêu rõ mã mục và căn cứ. Dự án sẽ tạm tách mục có tranh chấp khỏi bản phân phối tiếp theo trong khi xác minh.

### 2. Sửa dữ liệu trực tiếp bằng Git và Pull Request

1. Tạo một nhánh riêng từ `main` (ví dụ `git checkout -b fix/<ten-nhanh>`), không commit trực tiếp lên `main`.
2. Sửa đúng dòng cần chỉnh trong `raw/vi/*.jsonl` hoặc `raw/en/*.jsonl`. Giữ nguyên `input_id`, thứ tự dòng, mã hóa UTF-8 (LF, không BOM) và định dạng một đối tượng JSON mỗi dòng. Không đổi đồng loạt ID để ép khớp hai ngôn ngữ.
3. Chạy lệnh cập nhật khóa kiểm tra và xem lại thay đổi:

```sh
python tools/records.py --refresh-lock
git diff
```

4. Commit cả phần sửa trong `raw/` và tệp `sources.tsv` tương ứng rồi mở Pull Request kèm mô tả theo mẫu ở mục 1. Nếu có đổi chữ Hán hoặc pinyin, nêu rõ các ảnh và cách đọc cần kiểm tra lại.
5. Không sửa trực tiếp các tệp ZIP, bảng tra sinh tự động hoặc hồ sơ bản phát hành cũ trong `releases/`.

### 3. Quyền đóng góp và rà soát

Chỉ gửi nội dung tự viết hoặc có quyền đóng góp hợp pháp. Với phần đóng góp của mình:
* **Nội dung dữ liệu:** xác nhận trong Issue hoặc Pull Request rằng bạn đồng ý cấp phép theo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) mà vẫn giữ quyền tác giả; nêu riêng các điều kiện nếu có nguồn khác.
* **Mã công cụ (`tools/`):** xác nhận đóng góp tuân theo [Giấy phép MIT](tools/LICENSE).

Không đưa khóa truy cập, mật khẩu hoặc thông tin cá nhân vào Git. Dự án sẽ đối chiếu nguồn, kiểm tra cả hai bản Việt – Anh và chạy lại bước kiểm tra liên kết (`python tools/records.py`) trước khi gộp Pull Request. Nếu chưa đồng ý với kết luận, có thể trao đổi tiếp ngay trong Issue hoặc Pull Request và nêu rõ lý do.

---

## English

All data corrections, feedback and direct edits are handled through this GitHub repository via Issues or Pull Requests. For sensitive issues or copyright/privacy claims that require direct contact, see [SECURITY.md](SECURITY.md).

### 1. Suggest a correction or send feedback via GitHub Issue

If you spot an error without submitting a code change, open an Issue in this repository (using the **Data correction / feedback** template) with the details below:

```text
Version, set, locale, ID and line:
Field or image/audio path:
Current value, proposed change, reason and reference:
Author, rights, preferred credit and any AI use:
```

* **Text (Chinese text, pinyin, gloss, examples, allusions):** state the current value, proposed change, reason and reference.
* **Images:** include the image path and describe the mismatch in detail.
* **Audio:** include the Chinese text, pinyin, expected reading, audio path and timestamp if relevant. Never send another person's voice without consent.
* **Rights claims:** open an Issue (or email via [SECURITY.md](SECURITY.md)) with entry IDs and supporting information. The project will withhold disputed entries from further distribution during review.

### 2. Edit directly with Git and submit a Pull Request

1. Create a separate branch from `main` (for example `git checkout -b fix/<branch-name>`). Do not commit directly to `main`.
2. Edit only the target row in `raw/vi/*.jsonl` or `raw/en/*.jsonl`. Keep `input_id`, row order, UTF-8 encoding (LF, no BOM) and one JSON object per line. Do not renumber IDs across languages to align them.
3. Refresh the lockfile and inspect your diff:

```sh
python tools/records.py --refresh-lock
git diff
```

4. Commit both the `raw/` edit and the updated `sources.tsv`, then open a Pull Request with the details from Section 1. Flag image and pronunciation checks if Chinese text or pinyin changed.
5. Do not edit ZIP archives, generated indexes or earlier release records under `releases/`.

### 3. Contribution rights and review

Submit only work you created or have legal permission to contribute. For your contributions:
* **Data content:** confirm in the Issue or Pull Request that you license your own work under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) while keeping authorship; identify any third-party terms separately.
* **Tooling code (`tools/`):** confirm your changes are contributed under the [MIT License](tools/LICENSE).

Never commit credentials, passwords or personal information to Git. The project checks sources, both Vietnamese and English editions, and runs `python tools/records.py` before merging a Pull Request. If you disagree with a decision, follow up directly in the Issue or Pull Request with clear reasons.
