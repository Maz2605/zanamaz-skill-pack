# Brainstorm — ý tưởng đến thiết kế — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Thiết kế theo project

Đọc component conventions, UI stack và cách quản lý bundle hiện tại. Model TypeScript thuần có thể chứa gameplay state; Component nối lifecycle/UI theo pattern sẵn có, không tạo framework event/service mới mặc định.

Xác định serialized properties, Node hierarchy và asset references phải giữ. UI close có thể disable hoặc destroy: lựa chọn này quyết định listener, tween, scheduler và resource lifetime.

Resource ownership cần nhiều consumer cùng dùng asset, cache và scene changes. Đối chiếu [Creator resource management 3.8](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html) trước chọn cơ chế acquire/release; không mặc định gọi releaseAll khi đóng UI.
