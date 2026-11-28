# Brainstorm — ý tưởng đến thiết kế — Superpowers tùy chọn

## Chọn độ sâu khi Superpowers chủ trì

Đọc dependency thực có trước khi chọn stage/độ sâu. Chỉ dùng classification mà phiên bản đó định nghĩa; không tự áp nhánh bounded/architectural từ bản khác. Thiết kế/decisions đã đủ thì mang sang bước còn thiếu, không mở lại vòng duyệt mặc định.

Nếu có superpowers:brainstorming, dùng nó làm workflow chủ trì và bổ sung câu hỏi/game design trong references. Tuân thủ các stage của workflow thực sự được chọn; không khởi động vòng thiết kế thứ hai. Không có dependency: dùng 5 bước nội bộ, thảo luận rồi chốt trước implement. Host Plan mode cấm ghi file thì trình bày spec trong chat dù hướng dẫn dependency đề nghị lưu/commit.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.


## Mốc tương thích và fallback

Bridge được đối chiếu với nội dung Superpowers 7.0.1 ngày 2026-11-28, không phải cam kết cho mọi phiên bản. Dùng inventory và đọc skill dependency hiện có; version giống nhau vẫn cần kiểm stage thực tế. Thiếu dependency, thiếu reference hoặc cấu trúc thay đổi: báo giới hạn, dùng workflow nội bộ và giữ evidence/scope; không giả invocation hoặc cài plugin.

Nếu design, plan hoặc review đã xong, dùng kết quả đó làm input. Chỉ chạy bước còn thiếu theo task và dependency thực tế; không restart pipeline để tạo lại artifact đã có. Source-only eval cung cấp dependency text không kiểm được native invocation hay toàn bộ dependency chain.
