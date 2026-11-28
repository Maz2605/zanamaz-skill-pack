# Plan — kế hoạch triển khai game — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Dependency Creator

Đọc tsconfig, generated config và version trước đề xuất compiler options. Script/decorator changes cần Creator import/compile trước prefab wiring. Giữ class/property identities và UUID references.

Plan resource/bundle changes theo owner lifetime và consumer, có bước kiểm tra transition/cancellation. Editor extension cần boundary runtime vs editor, preview/validation và cách khôi phục thay đổi phù hợp API thực tế.

Nếu chưa có harness, chọn test logic TypeScript độc lập hoặc manual Creator scenario; không mặc định Jest/Vitest/Web runner đã cài. Chỉ ghi build/typecheck command từ package scripts hoặc toolchain thực tế.

## Phạm vi và đọc theo task

- [Task contracts loader và consumer](cocos-resources.md): chỉ đọc khi task đi qua boundary này.
