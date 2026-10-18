# Implement — triển khai đúng project — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Triển khai TypeScript

Giữ ccclass/property identities và module conventions. EventTarget on/off cần callback và context tương ứng; không dùng lambda mới khi cleanup nếu subscription giữ identity khác. Đọc owner của scheduler/tween thay vì giả disable luôn dọn tất cả.

Async load trả muộn phải xác minh node/session hiện tại trước apply. Không release asset còn được cache/consumer khác giữ; xem acquire/release semantics đúng phiên bản.

Giữ .meta/UUID và prefab properties; không sửa generated tsconfig để né lỗi. Nếu chỉ có source, báo Creator import/runtime chưa chạy. Đối chiếu [resource ownership](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html) trước đổi lifetime.
