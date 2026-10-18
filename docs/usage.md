# Dùng Game Dev Skills

Pack 1.1.0 cung cấp 9 skill cho Unity C# và Cocos Creator TypeScript, không cấp quyền filesystem hoặc cung cấp engine runtime. Cài theo installation guide và đọc giới hạn kiểm chứng trong release notes.

## Chọn cách gọi

Chưa rõ workflow: chọn game-dev trong inventory. Muốn cố định công việc: chọn trực tiếp brainstorm, analyze, plan, implement, debug, optimize, review hoặc test. Namespace/cú pháp theo host, không mặc định mọi runtime có /game-dev.

Ví dụ: “Analyze luồng load level và release tài nguyên, chưa sửa”; “Brainstorm queue popup phù hợp UI hiện có”; “Debug rồi sửa listener bị giữ sau close”; “Review diff, không fix”; “Test Design Only cho save migration”.

## Context và rules

AGENTS.md là entry ngắn, docs/agent giữ project-context, architecture và conventions. Thiếu rules thì đọc config/source và chỉ hỏi context có tác động lớn chưa xác định. Không tự tạo rules để làm task.

Xem templates/README.md. Không thêm verification vào rules; skill chọn checks phù hợp. Không tự ghi quyết định lâu dài từ tiến độ tạm hoặc ghi đè rules khi update template.

## Superpowers

| Công việc | Workflow có thể phối hợp |
|---|---|
| Brainstorm gồm design | brainstorming |
| Plan | writing-plans |
| Debug | systematic-debugging |
| Implement/test | execution, TDD, verification phù hợp task |
| Review | review workflow đúng giai đoạn |

Chỉ dùng dependency thực có; một workflow chủ trì. Thiếu Superpowers dùng workflow nội bộ. Không copy upstream hoặc kéo toàn pipeline cho mọi task.

## Plan mode

Plan mode là host state; plan skill bổ sung chuyên môn chia việc game. Bật mode không bảo đảm chọn skill. Muốn chắc chắn, chọn trực tiếp plan từ inventory. Gọi plan ở Default vẫn chỉ lập kế hoạch. Host cấm mutation thì spec/plan ở chat, không giả đã lưu file hoặc tự chuyển mode.

## Evidence

Thiếu Editor/MCP vẫn làm phần source được giao; ghi compilation, wiring, PlayMode/Creator/device checks chưa chạy. Packaging pass khác source-fixture model evaluation và khác engine runtime pass. Performance cần baseline và điều kiện so sánh tương đương, không suy FPS từ source.
