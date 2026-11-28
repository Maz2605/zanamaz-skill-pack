# Hồ sơ feature — Cocos Creator TypeScript

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

Ghi ccclass/components, scene/prefab entry points, serialized properties và .meta/UUID liên quan khi có evidence. Theo event target, callback/context identity, scheduler/tween owner và async completion khi Node disable/destroy. Disabled không đồng nghĩa destroyed.

Với assets/bundles, mô tả load/cache/consumer/release ownership và dependencies trực tiếp. Nếu chỉ đọc TypeScript, ghi rõ chưa kiểm hierarchy, overrides, Creator import/runtime; không suy typecheck pass thành scene wiring đúng.

## Phạm vi và đọc theo task

- [Hồ sơ resource và docs/source mismatch](cocos-resources.md): chỉ đọc khi task đi qua boundary này.
