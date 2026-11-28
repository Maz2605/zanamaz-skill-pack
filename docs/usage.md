# Dùng Game Dev Skills

Source hiện tại cung cấp 10 skill cho Unity C# và Cocos Creator TypeScript; bản phát hành 1.1.0 có 9. Pack không cấp quyền filesystem hoặc cung cấp engine runtime. Cài theo installation guide và đọc giới hạn kiểm chứng trong release notes.

## Chọn cách gọi

Chưa rõ workflow: chọn game-dev trong inventory. Muốn cố định công việc: chọn trực tiếp brainstorm, analyze, feature-docs, plan, implement, debug, optimize, review hoặc test. Namespace/cú pháp theo host, không mặc định mọi runtime có /game-dev.

Ví dụ: “Analyze luồng load level và release tài nguyên, chưa sửa”; “Brainstorm queue popup phù hợp UI hiện có”; “Debug rồi sửa listener bị giữ sau close”; “Review diff, không fix”; “Test Design Only cho save migration”.

## Context và rules

Source ưu tiên Creator 3.8.8 cho cả 2D/3D/mixed. Xác định patch, dimension theo subsystem,
camera/visibility, physics backend/groups, render pipeline và Web/native từ project.
Một Canvas không chứng minh toàn game là 2D. Unity giữ coverage hiện có; 2.x không
nhận API 3.8 mặc định. Chuyên đề Cocos được link trong references/cocos.md của từng
skill; chỉ đọc khi task đi qua boundary đó.

Router chuyển context/scope/decisions/evidence sang workflow nhận. Bước sau chỉ xác
minh phần thiếu hoặc mâu thuẫn, không thu thập lại toàn bộ project. Superpowers bridge
có mốc đối chiếu; classification/stage phải lấy từ dependency thực có, không áp từ bản khác.

AGENTS.md là entry ngắn, docs/agent giữ project-context, architecture và conventions. Thiếu rules thì đọc config/source và chỉ hỏi context có tác động lớn chưa xác định. Không tự tạo rules để làm task.

Xem templates/README.md. Không thêm verification vào rules; skill chọn checks phù hợp. Không tự ghi quyết định lâu dài từ tiến độ tạm hoặc ghi đè rules khi update template.

## Docs theo feature

Gọi feature-docs: “Đóng docs cho Popup hiện tại để phiên sau đọc tiếp” hoặc “Cập nhật docs SaveLoad theo thay đổi vừa làm”. Skill ưu tiên cấu trúc docs hiện có; khi chưa có, tạo `docs/features/README.md` và một hồ sơ `docs/features/<feature-name>.md`. Hồ sơ giữ flow, entry points, dependencies/ownership, wiring, constraints và mốc đối chiếu source; không thay implementation plan.

Analyze đọc mục lục và hồ sơ liên quan trước, rồi mở source cần thiết để xác minh. Không có docs thì truy code như trước. Docs thiếu/cũ thì phân tích phần còn thiếu từ code và báo mismatch; analyze không tự tạo/sửa docs. Khi được giao sửa feature, cập nhật hồ sơ bị ảnh hưởng trong scope để phiên sau có điểm bắt đầu đúng.

## Phối hợp Superpowers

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
