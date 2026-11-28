# Test — thiết kế, viết và chạy kiểm tra — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Creator tests

Đọc package scripts, tsconfig và harness sẵn có; không mặc định Jest/Vitest đã cài. Logic TypeScript thuần có thể test bằng runner hiện tại, Node/Component cần Creator runtime hoặc harness phù hợp engine.

Typecheck chỉ chứng minh phần type được cấu hình kiểm, không chứng minh import/decorators/prefab wiring. Test lifecycle phải tạo điều kiện enable/disable/destroy thật, event target/context đúng và async completion cũ.

Web runtime khác native/device; benchmark phải chỉ rõ target. Khi thiếu harness/Editor, trả test matrix và cách chạy thủ công có observable assertions, đánh dấu runtime not-run.

## Phạm vi và đọc theo task

- [Save migration và reward idempotency](cocos-save.md): chỉ đọc khi task đi qua boundary này.

Creator 3.8.8 EventTarget khử trùng cùng event/callback/target; thiếu cleanup không tự chứng minh callback nhân đôi như C# event. Kiểm identity, publisher và callback khi disabled. Nguồn: [CallbacksInvoker v3.8.8](https://github.com/cocos/cocos-engine/blob/v3.8.8/cocos/core/event/callbacks-invoker.ts).
