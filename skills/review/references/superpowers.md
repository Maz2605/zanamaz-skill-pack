# Review — findings có tác động — Superpowers tùy chọn

Có quy trình review đang chạy thì dùng checklist này bổ sung vào reviewer hiện tại, không khởi tạo thêm vòng review mặc định. Requesting-code-review/receiving-code-review được dùng khi đúng giai đoạn; việc sửa findings vẫn cần scope phù hợp. Thiếu Superpowers: findings-first workflow nội bộ đủ để review độc lập.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.


## Mốc tương thích và fallback

Bridge được đối chiếu với nội dung Superpowers 7.0.1 ngày 2026-11-28, không phải cam kết cho mọi phiên bản. Dùng inventory và đọc skill dependency hiện có; version giống nhau vẫn cần kiểm stage thực tế. Thiếu dependency, thiếu reference hoặc cấu trúc thay đổi: báo giới hạn, dùng workflow nội bộ và giữ evidence/scope; không giả invocation hoặc cài plugin.

Nếu design, plan hoặc review đã xong, dùng kết quả đó làm input. Chỉ chạy bước còn thiếu theo task và dependency thực tế; không restart pipeline để tạo lại artifact đã có. Source-only eval cung cấp dependency text không kiểm được native invocation hay toàn bộ dependency chain.
