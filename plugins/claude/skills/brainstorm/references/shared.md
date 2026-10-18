# Brainstorm — ý tưởng đến thiết kế — reasoning chung

## Câu hỏi chuyên môn

| Chủ đề | Quyết định cần chốt |
|---|---|
| Gameplay/progression | Trigger bắt đầu/kết thúc, state hợp lệ, reward commit một lần |
| Inventory | Stable item ID, stack limit, slot/equipment, nguồn item definition |
| UI flow | Queue/stack/exclusive, input lock, back/close, scene transition |
| Save | Schema version, defaults, migration, dữ liệu hỏng và ghi thất bại |
| Resources | Ai load, ai giữ, khi nào release, consumer còn sống |

## Thiết kế đủ dùng

Inventory nhỏ có thể dùng model list + service hiện có; chỉ dùng event bus mới khi consumer độc lập thực sự cần. So sánh chi phí debug/test với khả năng mở rộng, không mặc định nhiều layer tốt hơn.

Popup queue: chốt queued/opening/open/closing và chủ thể được phép chuyển state. Close giữa animation hoặc scene đổi giữa load cần kết quả rõ: cancel, bỏ continuation cũ hay hoàn tất. Ghi contract và failure path, không chỉ sơ đồ happy path.

Level progression: tách điều kiện hoàn thành khỏi commit reward; chọn cách chống retry gây thưởng hai lần. Save schema mới cần biết đọc dữ liệu cũ bằng gì trước khi chọn representation.

Acceptance nên quan sát được, ví dụ mở/đóng nhanh không để input khóa vĩnh viễn; không dùng “dễ mở rộng” như tiêu chí duy nhất.
