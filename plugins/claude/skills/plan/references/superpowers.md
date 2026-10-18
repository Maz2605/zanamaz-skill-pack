# Plan — kế hoạch triển khai game — Superpowers tùy chọn

Có writing-plans thì dùng phương pháp chia task/self-review của nó, thêm dependency code/assets/data ở đây. Nếu nó yêu cầu spec còn thiếu, làm rõ brief thay vì giả có file. Không ghi/commit khi host Plan mode cấm. Skill không điều khiển UI mode; muốn chắc chắn dùng skill, gọi trực tiếp tên runtime hiển thị. Không có Superpowers: dùng workflow nội bộ và task contracts trong shared.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.
