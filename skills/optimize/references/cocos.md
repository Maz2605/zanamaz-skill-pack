# Optimize — hiệu năng dựa trên phép đo — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Creator measurement

Chọn browser tooling cho Web hoặc native profiler cho native target; ghi build config, device/browser và warmup. Đọc trace JS/engine/rendering trước kết luận TypeScript là bottleneck.

Điều tra node count/lifetime, UI batching, texture/material changes và resource loading theo trace. Không suy draw-call giảm đồng nghĩa frame time giảm. Asset release cần giữ consumer đang dùng và cache policy.

Tra [Creator native profiler 3.8](https://docs.cocos.com/creator/3.8/manual/en/advanced-topics/profiler.html) đúng target/version. Thiếu runtime thì báo chưa đo, không giả memory/FPS bằng phân tích source.
