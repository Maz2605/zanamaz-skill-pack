# Test — thiết kế, viết và chạy kiểm tra — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Creator tests

Đọc package scripts, tsconfig và harness sẵn có; không mặc định Jest/Vitest đã cài. Logic TypeScript thuần có thể test bằng runner hiện tại, Node/Component cần Creator runtime hoặc harness phù hợp engine.

Typecheck chỉ chứng minh phần type được cấu hình kiểm, không chứng minh import/decorators/prefab wiring. Test lifecycle phải tạo điều kiện enable/disable/destroy thật, event target/context đúng và async completion cũ.

Web runtime khác native/device; benchmark phải chỉ rõ target. Khi thiếu harness/Editor, trả test matrix và cách chạy thủ công có observable assertions, đánh dấu runtime not-run.
