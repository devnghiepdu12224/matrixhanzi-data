## Mô tả thay đổi / Summary

- Phiên bản / bộ / ngôn ngữ / ID bị ảnh hưởng (Version / set / locale / ID):
- Lý do sửa và nguồn đối chiếu (Reason and reference):
- Ảnh hoặc cách đọc cần kiểm tra lại nếu có đổi chữ Hán/pinyin (Image or audio checks if text/pinyin changed):

## Kiểm tra bắt buộc / Checklist

- [ ] Chỉ sửa đúng dòng trong `raw/vi/*.jsonl` hoặc `raw/en/*.jsonl` (giữ nguyên `input_id`, thứ tự, UTF-8 LF không BOM).
- [ ] Không đổi đồng loạt ID để ép khớp hai ngôn ngữ.
- [ ] Đã chạy `python tools/records.py --refresh-lock` và kiểm tra `git diff` (bao gồm `sources.tsv`).
- [ ] Không sửa trực tiếp ZIP, bảng tra sinh tự động hoặc tệp trong `releases/`.
- [ ] Đóng góp dữ liệu tuân theo **CC BY 4.0** (hoặc đã nêu rõ điều kiện nguồn khác); thay đổi trong `tools/` tuân theo **MIT License**.
