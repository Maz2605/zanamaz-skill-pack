# Implement — triển khai đúng project — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Triển khai TypeScript

Giữ ccclass/property identities và module conventions. EventTarget on/off cần callback và context tương ứng; không dùng lambda mới khi cleanup nếu subscription giữ identity khác. Đọc owner của scheduler/tween thay vì giả disable luôn dọn tất cả.

Async load trả muộn phải xác minh node/session hiện tại trước apply. Không release asset còn được cache/consumer khác giữ; xem acquire/release semantics đúng phiên bản.

Giữ .meta/UUID và prefab properties; không sửa generated tsconfig để né lỗi. Nếu chỉ có source, báo Creator import/runtime chưa chạy. Đối chiếu [resource ownership](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html) trước đổi lifetime.

## Phạm vi và đọc theo task

- [UI/async/pooled lifecycle](cocos-ui.md): chỉ đọc khi task đi qua boundary này.

- [Animation và material ownership](cocos-rendering.md): chỉ đọc khi task đi qua boundary này.
