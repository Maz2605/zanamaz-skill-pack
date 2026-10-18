# Implement — triển khai đúng project — Superpowers tùy chọn

Thiết kế/plan đã có thì dùng executing-plans theo lựa chọn thực thi của người dùng; không ép tạo plan cho mọi fix nhỏ. TDD và verification-before-completion bổ sung khi phù hợp task. Nếu scope chưa rõ về behavior mới, handoff brainstorm trước thay vì implement phỏng đoán. Thiếu Superpowers vẫn dùng workflow source→check→change→verify nội bộ.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.
