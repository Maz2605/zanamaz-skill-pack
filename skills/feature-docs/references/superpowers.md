# Feature docs — Superpowers tùy chọn

Đây là hồ sơ hiện trạng để đọc lại, không phải thiết kế mới hoặc implementation plan. Không bắt chạy brainstorming/writing-plans cho tác vụ đóng docs đã được giao rõ. Nếu đang thực hiện thay đổi có workflow chủ trì, cập nhật hồ sơ ở bước docs trong cùng scope; không khởi động lại pipeline.

Chỉ dùng dependency trong inventory thực tế. Thiếu Superpowers vẫn dùng workflow nội bộ. Kiểm links/source và diff trước khi báo hoàn thành; không giả invocation, không tự cài dependency và không gọi lại router game-dev.


## Mốc tương thích và fallback

Bridge được đối chiếu với nội dung Superpowers 7.0.1 ngày 2026-11-28, không phải cam kết cho mọi phiên bản. Dùng inventory và đọc skill dependency hiện có; version giống nhau vẫn cần kiểm stage thực tế. Thiếu dependency, thiếu reference hoặc cấu trúc thay đổi: báo giới hạn, dùng workflow nội bộ và giữ evidence/scope; không giả invocation hoặc cài plugin.

Nếu design, plan hoặc review đã xong, dùng kết quả đó làm input. Chỉ chạy bước còn thiếu theo task và dependency thực tế; không restart pipeline để tạo lại artifact đã có. Source-only eval cung cấp dependency text không kiểm được native invocation hay toàn bộ dependency chain.
