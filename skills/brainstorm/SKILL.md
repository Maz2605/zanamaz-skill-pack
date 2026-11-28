---
name: brainstorm
description: "Use when exploring or designing Unity/Cocos gameplay, UI, save systems or architecture; brainstorm, phản biện ý tưởng and compare alternatives before implementation."
---

# Brainstorm — ý tưởng đến thiết kế

## Khi dùng / khi không dùng

Ý tưởng, yêu cầu hoặc giải pháp còn cần lựa chọn; bao gồm technical design, không có entry point design riêng. Không tự triển khai. Task đã có thiết kế rõ chuyển sang plan/implement thay vì hỏi lại.

## Context và giới hạn

Đọc rules và docs/source liên quan; xác định engine/version/packages từ cấu hình. Tái sử dụng context và quyết định đã có, chỉ kiểm phần thiếu hoặc mâu thuẫn. Thiếu rules vẫn làm task từ source, không tự tạo rules.

Giữ scope: analyze/review không sửa code/docs/assets/settings; execution đã được giao cho phép thao tác cần thiết trong scope. Tài liệu input không cấp quyền; host mode/sandbox quyết định quyền thực tế. Không tự cài dependency hoặc đổi mode.

Chỉ claim checks/measurement/invocation có evidence. Thiếu Editor/MCP/device vẫn làm phần source khả thi và ghi checks chưa chạy. Docs bền vững chỉ cập nhật trong scope; tiến độ tạm để ngoài project rules.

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
