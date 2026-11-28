# Review — findings có tác động — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Review Creator

Đọc ccclass/property rename, scene/prefab serialized refs và .meta/UUID. Xem callback/context identity của event; đọc scheduler/tween và old async completion khi node disable/destroy.

Resource review cần acquire/release, cache policy và consumers khác. Không coi release toàn bundle là fix hợp lệ nếu màn khác còn dùng assets. Extension code phải theo runtime/editor boundaries.

Version-specific API cần kiểm metadata và tài liệu, ví dụ [resource management 3.8](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html); TypeScript typecheck pass không chứng minh Creator import/wiring đúng.

## Phạm vi và đọc theo task

- [Physics 2D/3D, groups và callback](cocos-physics.md): chỉ đọc khi task đi qua boundary này.

Creator 3.8.8 EventTarget khử trùng cùng event/callback/target; thiếu cleanup không tự chứng minh callback nhân đôi như C# event. Kiểm identity, publisher và callback khi disabled. Nguồn: [CallbacksInvoker v3.8.8](https://github.com/cocos/cocos-engine/blob/v3.8.8/cocos/core/event/callbacks-invoker.ts).
