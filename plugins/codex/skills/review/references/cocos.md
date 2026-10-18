# Review — findings có tác động — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Review Creator

Đọc ccclass/property rename, scene/prefab serialized refs và .meta/UUID. Xem callback/context identity của event; đọc scheduler/tween và old async completion khi node disable/destroy.

Resource review cần acquire/release, cache policy và consumers khác. Không coi release toàn bundle là fix hợp lệ nếu màn khác còn dùng assets. Extension code phải theo runtime/editor boundaries.

Version-specific API cần kiểm metadata và tài liệu, ví dụ [resource management 3.8](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html); TypeScript typecheck pass không chứng minh Creator import/wiring đúng.
