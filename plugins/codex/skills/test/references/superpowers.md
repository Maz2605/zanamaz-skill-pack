# Test — thiết kế, viết và chạy kiểm tra — Superpowers tùy chọn

Khi implement behavior đã được giao, TDD bổ sung red→green; verification-before-completion yêu cầu fresh evidence. Design Only không tự tạo tests hoặc fix production chỉ để theo TDD. Không có Superpowers: dùng input/assertion→run→report nội bộ, vẫn phân biệt fail với not-run.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.
