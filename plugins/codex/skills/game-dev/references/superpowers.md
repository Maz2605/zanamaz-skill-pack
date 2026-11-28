# Game Dev — tiếp nhận và chọn workflow — Superpowers tùy chọn

Đầu tiên chọn skill game, sau đó chỉ phối hợp Superpowers liên quan: brainstorm→brainstorming; plan→writing-plans; debug→systematic-debugging; implement/test→TDD/execution/verification theo task; review→review workflow khi phù hợp. Analyze/optimize không tự kéo toàn pipeline. Không có Superpowers thì skill game chạy độc lập. Plan mode là host state, router không tự bật/tắt hoặc claim đã chọn plan chỉ vì mode đang bật.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.


## Mốc tương thích và fallback

Bridge được đối chiếu với nội dung Superpowers 7.0.1 ngày 2026-11-28, không phải cam kết cho mọi phiên bản. Dùng inventory và đọc skill dependency hiện có; version giống nhau vẫn cần kiểm stage thực tế. Thiếu dependency, thiếu reference hoặc cấu trúc thay đổi: báo giới hạn, dùng workflow nội bộ và giữ evidence/scope; không giả invocation hoặc cài plugin.

Nếu design, plan hoặc review đã xong, dùng kết quả đó làm input. Chỉ chạy bước còn thiếu theo task và dependency thực tế; không restart pipeline để tạo lại artifact đã có. Source-only eval cung cấp dependency text không kiểm được native invocation hay toàn bộ dependency chain.
