# Plan — kế hoạch triển khai game — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Dependency Creator

Đọc tsconfig, generated config và version trước đề xuất compiler options. Script/decorator changes cần Creator import/compile trước prefab wiring. Giữ class/property identities và UUID references.

Plan resource/bundle changes theo owner lifetime và consumer, có bước kiểm tra transition/cancellation. Editor extension cần boundary runtime vs editor, preview/validation và cách khôi phục thay đổi phù hợp API thực tế.

Nếu chưa có harness, chọn test logic TypeScript độc lập hoặc manual Creator scenario; không mặc định Jest/Vitest/Web runner đã cài. Chỉ ghi build/typecheck command từ package scripts hoặc toolchain thực tế.
