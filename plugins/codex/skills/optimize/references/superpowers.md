# Optimize — hiệu năng dựa trên phép đo — Superpowers tùy chọn

Systematic-debugging có thể chủ trì tìm bottleneck như một giả thuyết cần kiểm chứng; verification-before-completion kiểm claim kết quả. Không chạy thêm một vòng debug nếu đã có profile evidence đủ. Không có Superpowers: dùng measurement→hypothesis→one change→retest nội bộ. Chỉ implement khi scope cho phép.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.
