# Brainstorm — ý tưởng đến thiết kế — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Thiết kế theo project

Đọc component conventions, UI stack và cách quản lý bundle hiện tại. Model TypeScript thuần có thể chứa gameplay state; Component nối lifecycle/UI theo pattern sẵn có, không tạo framework event/service mới mặc định.

Xác định serialized properties, Node hierarchy và asset references phải giữ. UI close có thể disable hoặc destroy: lựa chọn này quyết định listener, tween, scheduler và resource lifetime.

Resource ownership cần nhiều consumer cùng dùng asset, cache và scene changes. Đối chiếu [Creator resource management 3.8](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html) trước chọn cơ chế acquire/release; không mặc định gọi releaseAll khi đóng UI.

## Phạm vi và đọc theo task

- [Thiết kế world 3D và HUD 2D](cocos-spatial.md): chỉ đọc khi task đi qua boundary này.
