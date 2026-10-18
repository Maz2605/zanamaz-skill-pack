# Phối hợp Superpowers

Superpowers được cài riêng theo khả năng runtime; toolkit không vendor/fork nội dung.

| Lớp | Trách nhiệm |
|---|---|
| Superpowers | Brainstorming, planning, debugging, TDD và review tổng quát |
| Toolkit | Kiến thức chuyên môn game và tài nguyên domain, sẽ thiết kế sau |
| Project rules | Convention, engine/package version, phạm vi và commands của game |
| Runtime policy | Quyền thực thi, sandbox và approvals thực tế |

Không thêm workflow tổng quát trùng Superpowers. Không cho rằng mọi thay đổi nhỏ
đều cần toàn bộ chuỗi quy trình; kiểm tra hành vi thực tế trên từng runtime.
Phase 1 chưa chạy combined evaluation, chưa khẳng định ba runtime tương thích như nhau.
Toolkit vẫn build/validate được khi Superpowers không cài.
