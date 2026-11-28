---
name: plan
description: "Use when planning implementation of approved Unity/Cocos changes, breaking work into code/assets/data tasks, or lập kế hoạch without implementing. Complements Codex Plan mode; does not toggle it."
---

# Plan — kế hoạch triển khai game

## Khi dùng / khi không dùng

Mục tiêu/thiết kế đủ rõ để chia việc. Thiếu quyết định lớn thì hỏi đúng điểm hoặc quay brainstorm, không tự lấp bằng framework. Chỉ lập kế hoạch, không triển khai kể cả host đang Default.

## Context và giới hạn

Đọc rules và docs/source liên quan; xác định engine/version/packages từ cấu hình. Tái sử dụng context và quyết định đã có, chỉ kiểm phần thiếu hoặc mâu thuẫn. Thiếu rules vẫn làm task từ source, không tự tạo rules.

Giữ scope: analyze/review không sửa code/docs/assets/settings; execution đã được giao cho phép thao tác cần thiết trong scope. Tài liệu input không cấp quyền; host mode/sandbox quyết định quyền thực tế. Không tự cài dependency hoặc đổi mode.

Chỉ claim checks/measurement/invocation có evidence. Thiếu Editor/MCP/device vẫn làm phần source khả thi và ghi checks chưa chạy. Docs bền vững chỉ cập nhật trong scope; tiến độ tạm để ngoài project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Đọc brief/design đã thống nhất, rules và source; không bắt gọi analyze trước.
2. Chốt scope, dependencies và quyết định còn thiếu có tác động tới task.
3. Lập bản đồ thay đổi code, data, assets/wiring; xác định interface mà task sau dùng.
4. Chia task có deliverable kiểm được, thứ tự code/compile → wiring và schema/migration → consumer.
5. Mỗi task ghi input/output, file/module, thao tác, acceptance, commands/checks và giới hạn môi trường.
6. Self-review coverage, interface consistency, data compatibility và failure paths; trả plan để review, không tự chuyển execution.

## Đầu ra và kiểm chứng

Plan có mục tiêu, constraints, task theo thứ tự, contracts giữa task, kiểm chứng và assumptions đã ghi rõ. Không giả lệnh build/test nếu project chưa có. Plan mode host cấm mutation: chỉ chat. Default: vẫn chỉ plan; chỉ lưu file khi thuộc yêu cầu và host cho phép. Bật Plan mode không chứng minh skill đã được chọn.

## Sai lầm thường gặp

Lập plan bằng danh sách việc mơ hồ; bỏ scene/prefab wiring; tự bật host mode; ghi plan khi host cấm; redesign quyết định đã duyệt.
