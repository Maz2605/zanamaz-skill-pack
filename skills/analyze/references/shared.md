# Analyze — hiểu hệ thống đang có — reasoning chung

## Truy vết có điểm dừng

Bắt đầu từ trigger: bấm nút, vào scene, load save hoặc callback. Ghi input → điều kiện → state → side effect. Event bus cần đọc publisher và subscriber. Async cần đọc continuation và điều kiện lifetime sau await.

| Câu hỏi | Evidence |
|---|---|
| Ai giữ state? | Chỗ ghi và consumer, không chỉ getter |
| Ai giữ resource? | Acquire/cache/release và owner khác |
| Callback lặp vì sao? | Identity đăng ký, vòng enable/disable, cleanup |
| Đổi interface ảnh hưởng đâu? | Caller, serialized data, save version, UI binding |

## Ví dụ popup

Enable thêm listener, disable không gỡ: source chứng minh đường đăng ký không cân bằng. Giả thuyết: mở lại nhận nhiều callback. Muốn kết luận runtime cần reproduction/trace; không suy FPS hoặc số byte rò rỉ.

Save: decode → validate → migrate → apply state. Progression: win/lose → commit reward → advance level; xem reward có thể commit hai lần không. Dừng khi trả lời được câu hỏi và nêu boundary chưa đọc, không mở rộng thành audit toàn game.
