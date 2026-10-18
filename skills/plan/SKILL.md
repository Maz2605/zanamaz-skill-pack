---
name: plan
description: "Use when planning implementation of approved Unity/Cocos changes, breaking work into code/assets/data tasks, or lập kế hoạch without implementing. Complements Codex Plan mode; does not toggle it."
---

# Plan — kế hoạch triển khai game

## Khi dùng / khi không dùng

Mục tiêu/thiết kế đủ rõ để chia việc. Thiếu quyết định lớn thì hỏi đúng điểm hoặc quay brainstorm, không tự lấp bằng framework. Chỉ lập kế hoạch, không triển khai kể cả host đang Default.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi docs liên quan và source thực tế. Xác định engine/version và packages từ cấu hình; không coi docs là sự thật khi chưa đối chiếu. Nếu chưa có rules, đọc cấu hình/source để làm task; không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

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
