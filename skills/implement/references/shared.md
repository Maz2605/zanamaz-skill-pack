# Implement — triển khai đúng project — reasoning chung

## Chọn chỗ sửa

Tìm owner hiện tại của state và side effect. Một popup adapter không nên tự thành nơi ghi save nếu project đã có service. Dùng contract hiện có trước khi tạo interface mới.

| Thay đổi | Điều cần giữ |
|---|---|
| UI | State transition, input lock release, close/reopen semantics |
| Save | Validate trước apply, schema migration, không overwrite dữ liệu tốt khi lỗi |
| Gameplay | Win/lose và reward idempotency, reset khi retry |
| Async/resource | Owner, cancellation/stale completion và release sau consumer cuối |

## Ví dụ listener

Nếu lifecycle đăng ký theo enable, cleanup cần theo lifetime tương ứng của publisher/subscriber; giữ cùng callback identity. Reopen hai lần phải vẫn một callback mỗi event; sau close không còn callback nếu contract yêu cầu vậy. Không thêm singleton/event bus chỉ để sửa một subscription.

Khi load async trả sau close, kiểm tra generation/token/lifetime hiện có trước apply; giải phóng kết quả không dùng theo API ownership thực tế. Cancellation request không chứng minh callback sẽ không chạy.

Editor tool: validate input trước mutation, preview/batch summary khi phù hợp; có Undo hoặc recovery path và không chạm asset ngoài selection/task.
