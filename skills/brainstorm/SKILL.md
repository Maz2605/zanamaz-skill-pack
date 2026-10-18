---
name: brainstorm
description: "Use when exploring or designing Unity/Cocos gameplay, UI, save systems or architecture; brainstorm, phản biện ý tưởng and compare alternatives before implementation."
---

# Brainstorm — ý tưởng đến thiết kế

## Khi dùng / khi không dùng

Ý tưởng, yêu cầu hoặc giải pháp còn cần lựa chọn; bao gồm technical design, không có entry point design riêng. Không tự triển khai. Task đã có thiết kế rõ chuyển sang plan/implement thay vì hỏi lại.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi docs liên quan và source thực tế. Xác định engine/version và packages từ cấu hình; không coi docs là sự thật khi chưa đối chiếu. Nếu chưa có rules, đọc cấu hình/source để làm task; không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Đọc mục tiêu và context project; hỏi một câu trọng tâm nếu thiếu purpose/success criteria.
2. Phản ánh điều đã hiểu, phân biệt constraints thực tế với assumptions.
3. Đưa 2–3 phương án có đánh đổi và khuyến nghị, tận dụng implementation đang có.
4. Cùng chốt state/data flow, component boundaries, interfaces, ownership/lifecycle và error paths; cân độ sâu theo task.
5. Xác nhận thiết kế ở mức phù hợp, ghi unresolved decisions. Chưa triển khai hoặc tự đổi docs chính thức. Chỉ ghi spec khi được yêu cầu/thuộc workflow và host cho phép.

## Đầu ra và kiểm chứng

Mục tiêu/constraints → options và trade-offs → thiết kế được chọn → edge cases/acceptance → quyết định còn thiếu. Task nhỏ dùng chat; hệ thống lớn dùng spec theo workflow chủ trì. Chỉ handoff plan khi thiết kế đủ rõ.

## Sai lầm thường gặp

Chọn pattern trước hiểu game; đưa framework cho tính năng nhỏ; tách design thành vòng duyệt trùng; tưởng đồng ý ý tưởng là cho phép sửa production.
