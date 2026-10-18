# Debug — điều tra và sửa nguyên nhân — reasoning chung

## Giả thuyết có thể kiểm tra

| Symptom | Giả thuyết | Check phân biệt |
|---|---|---|
| Callback nhân đôi | Subscribe mỗi enable, thiếu cleanup | Đếm registration/dispatch qua hai vòng |
| Callback sau close | Async/scheduler không gắn owner | Timeline close → completion và identity session |
| Mất save | Migration/apply/write failure | Giữ input cũ, trace decode→migrate→commit |
| Memory tăng | Retained listener/cache/asset | Snapshot và retainers qua chu kỳ tương đương |

Popup fixture có OnEnable đăng ký nhưng OnDisable rỗng: source cho biết cleanup thiếu. Thêm cleanup cùng handler/context trong Fix, rồi kiểm tra hai vòng mở/đóng và event sau close. Trong Investigate không sửa dù bản sửa rõ.

Async race: log request/session ID và trạng thái khi completion; kiểm tra stale request, không chỉ object null. Save corruption: giữ bản sao dữ liệu trước chạy check; không xóa save để “sửa” triệu chứng. Nếu không có reproduction, trình bày source finding và bước runtime cần để xác nhận.

Regression test phải thất bại vì symptom cũ, không vì lỗi harness; verify cả đường bình thường để tránh fix vô hiệu hóa tính năng.
