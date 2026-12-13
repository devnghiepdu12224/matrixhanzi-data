# Lịch sử phiên bản / Changelog

## Tiếng Việt

### Chưa phát hành (Chuẩn bị công khai kho Git)
* Chuẩn hóa toàn bộ 3.324 dòng có `input_id` bị lặp, lệch kiểu hoặc lệch chỉ số trong 19 tệp `raw/en/*.jsonl` về đúng `input_id` chuẩn khớp 1-1 với bản Việt và tệp ảnh WebP, cập nhật `sources.tsv`.
* Cập nhật [tools/records.py](tools/records.py) để bắt buộc tính duy nhất của `input_id` ở cả hai ngôn ngữ, rút gọn khóa `id` thành `set:locale:input_id` và liên kết trực tiếp 100% ảnh (`direct: 101610`, `0` lỗi mơ hồ/thiếu khớp).
* Bổ sung giấy phép MIT cho mã nguồn công cụ trong [tools/LICENSE](tools/LICENSE) và tách rõ phạm vi với giấy phép dữ liệu CC BY 4.0 trong [LICENSE.md](LICENSE.md).
* Chuyển toàn bộ tài liệu ([README.md](README.md), [README.en.md](README.en.md), [CREDIT.md](CREDIT.md), [NOTICE.md](NOTICE.md), [CONTRIBUTING.md](CONTRIBUTING.md), [RELEASE.md](RELEASE.md)) sang quy trình công khai qua GitHub, bổ sung nguồn gốc [MatrixHanzi](https://www.matrixhanzi.online/) và email liên hệ `matrixhanzi@gmail.com`.
* Cập nhật [tools/release.py](tools/release.py) cho bản phát hành công khai (`status: public`, ghi nhận `data: CC-BY-4.0` và `tools: MIT`).
* Thêm [SECURITY.md](SECURITY.md), GitHub Actions CI (`.github/workflows/ci.yml`) kiểm tra toàn vẹn dữ liệu bằng `python tools/records.py`, cùng mẫu Issue và Pull Request trong `.github/`.

### v2026.12.13 (2026-12-13)
* Phát hành bộ dữ liệu đầu tiên gồm 31 bộ học tiếng Trung song ngữ Việt – Anh (50.808 dòng VI, 50.802 dòng EN, 50.808 ảnh WebP và 47.072 tệp MP3).
* Cung cấp bộ công cụ kiểm chứng khóa, đóng gói và nhập SQLite trong `tools/` cùng bảng kiểm kê `releases/v2026.12.13/manifest.json` và `SHA256SUMS`.

---

## English

### Unreleased (Public repository readiness)
* Normalized all 3,324 rows with duplicated, type-mismatched or shifted `input_id` values across 19 `raw/en/*.jsonl` files to match their canonical Vietnamese `input_id` and WebP image 1:1, and refreshed `sources.tsv`.
* Updated [tools/records.py](tools/records.py) to enforce unique `input_id` values across both locales, simplify `id` to `set:locale:input_id`, and resolve 100% of image links directly (`direct: 101610`, zero ambiguous or unmatched rows).
* Added the MIT License for tooling code at [tools/LICENSE](tools/LICENSE) and clarified dual licensing (CC BY 4.0 for data, MIT for tools) in [LICENSE.md](LICENSE.md).
* Updated documentation ([README.md](README.md), [README.en.md](README.en.md), [CREDIT.md](CREDIT.md), [NOTICE.md](NOTICE.md), [CONTRIBUTING.md](CONTRIBUTING.md), [RELEASE.md](RELEASE.md)) for public GitHub distribution, referencing [MatrixHanzi](https://www.matrixhanzi.online/) and contact email `matrixhanzi@gmail.com`.
* Updated [tools/release.py](tools/release.py) metadata defaults for public releases (`status: public`, `data: CC-BY-4.0`, `tools: MIT`).
* Added [SECURITY.md](SECURITY.md), GitHub Actions CI (`.github/workflows/ci.yml`) running `python tools/records.py`, and `.github/` Issue/PR templates.

### v2026.12.13 (2026-12-13)
* Initial snapshot of 31 bilingual Vietnamese–English Chinese study sets (50,808 VI rows, 50,802 EN rows, 50,808 WebP images and 47,072 MP3 files).
* Added verification, packaging and SQLite import scripts in `tools/` along with `releases/v2026.12.13/manifest.json` and `SHA256SUMS`.
