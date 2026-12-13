# Đề nghị sửa / Suggest a correction

## Tiếng Việt

Nếu bạn có quyền truy cập, hãy mở một issue riêng trong kho hoặc gửi đề nghị cho dự án qua kênh riêng đã thống nhất. Không cần biết Git. Nếu bạn không có quyền truy cập, có thể gửi thông tin về lỗi qua kênh liên hệ của MatrixHanzi. Không đăng bản sao dữ liệu riêng tư lên diễn đàn công cộng.

```text
Phiên bản, bộ, ngôn ngữ, ID và dòng:
Trường hoặc đường dẫn ảnh/âm:
Hiện tại, đề xuất, lý do và nguồn đối chiếu:
Tác giả, quyền sử dụng, cách ghi công, có dùng AI không:
```

Với ảnh, mô tả chi tiết sai. Với âm, nêu chữ, pinyin, cách đọc dự kiến và mốc thời gian nếu có. Đừng gửi giọng người khác khi chưa được đồng ý. Với khiếu nại quyền, gửi riêng mã mục và căn cứ. Dự án sẽ tạm tách mục có tranh chấp khỏi bản phân phối tiếp theo trong khi xác minh.

Nếu được phép gửi pull request, sửa đúng dòng trong `raw/vi` hoặc `raw/en` trên nhánh riêng. Giữ ID, thứ tự, UTF-8 và một đối tượng JSON mỗi dòng. Không đổi đồng loạt ID để khớp hai ngôn ngữ. Chạy `python tools/records.py --refresh-lock`, xem lại `git diff` và gửi kèm phần đổi của `sources.tsv`. Không sửa ZIP, bảng tra sinh tự động hay bản kê của bản cũ. Nếu đổi chữ hoặc pinyin, nêu cả ảnh và các cách đọc cần kiểm tra lại.

Chỉ gửi nội dung tự viết hoặc có quyền đóng góp. Với phần tự viết, hãy xác nhận bạn đồng ý cấp theo CC BY 4.0 mà vẫn giữ quyền tác giả. Nêu riêng các điều kiện của nguồn khác. Không tải dữ liệu riêng lên dịch vụ AI, không gửi khóa truy cập hoặc thông tin cá nhân. Dự án đối chiếu nguồn, kiểm cả hai bản và chạy lại kiểm tra liên kết trước khi chấp nhận. Nếu chưa đồng ý với quyết định, có thể đề nghị xem xét lại và nêu rõ lý do.

## English

Open a private issue if you have access, or contact the project privately. You do not need Git. Without repository access, use the MatrixHanzi contact channel. Do not post copies of private material in public.

```text
Version, set, locale, ID and line:
Field or image/audio path:
Current value, proposed change, reason and reference:
Author, rights, preferred credit and any AI use:
```

For images, describe the mismatch. For audio, include the Chinese text, pinyin, expected reading and timestamp if relevant. Never send another person's voice without consent. Send rights claims privately with entry IDs and supporting information. The project will withhold disputed entries from further distribution during review.

For authorized pull requests, edit the source row in `raw/vi` or `raw/en` on a separate branch. Keep IDs, order, UTF-8 and one JSON object per line. Do not renumber the languages to align them. Run `python tools/records.py --refresh-lock`, review `git diff` and include the `sources.tsv` update. Do not edit generated indexes, archives or earlier release records. Flag image and pronunciation checks if text or pinyin changed.

Submit work you created or have permission to contribute. Confirm CC BY 4.0 for your own contributions. You keep authorship. Identify third party terms separately. Do not send private files to AI services or include credentials or personal information. The project checks sources, both editions and media links before merging. Ask for a review with clear reasons if you disagree with a decision.
