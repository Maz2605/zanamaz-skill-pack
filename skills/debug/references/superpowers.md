# Debug — điều tra và sửa nguyên nhân — Superpowers tùy chọn

Có systematic-debugging thì nó chủ trì reproduction/hypothesis/root cause; skill này cung cấp symptom checks theo engine. Giữ Investigate/Fix theo scope người dùng, không để workflow mở rộng quyền. Fix behavior dùng regression/TDD và verification phù hợp. Không có dependency vẫn thực hiện cùng chuỗi evidence nội bộ; không chờ cài plugin.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.
