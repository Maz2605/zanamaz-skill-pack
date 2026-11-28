# Optimize — hiệu năng dựa trên phép đo — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Creator measurement

Chọn browser tooling cho Web hoặc native profiler cho native target; ghi build config, device/browser và warmup. Đọc trace JS/engine/rendering trước kết luận TypeScript là bottleneck.

Điều tra node count/lifetime, UI batching, texture/material changes và resource loading theo trace. Không suy draw-call giảm đồng nghĩa frame time giảm. Asset release cần giữ consumer đang dùng và cache policy.

Tra [Creator native profiler 3.8](https://docs.cocos.com/creator/3.8/manual/en/advanced-topics/profiler.html) đúng target/version. Thiếu runtime thì báo chưa đo, không giả memory/FPS bằng phân tích source.

## Phạm vi và đọc theo task

- [Rendering/material/animation và profile](cocos-rendering.md): chỉ đọc khi task đi qua boundary này.
