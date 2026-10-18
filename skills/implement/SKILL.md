---
name: implement
description: "Use when implementing authorized Unity/Cocos features or scoped refactors, including code, serialization and scene/prefab integration; triển khai tính năng, not analysis-only requests."
---

# Implement — triển khai đúng project

## Khi dùng / khi không dùng

Task yêu cầu thực hiện thay đổi rõ ràng, có thiết kế đủ dùng hoặc yêu cầu cụ thể. Không dùng để tự sửa khi chỉ được review/analyze; thiếu quyết định lớn cần làm rõ trước.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi docs liên quan và source thực tế. Xác định engine/version và packages từ cấu hình; không coi docs là sự thật khi chưa đối chiếu. Nếu chưa có rules, đọc cấu hình/source để làm task; không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Đọc task, conventions, source và thiết kế/plan nếu có; tái sử dụng quyết định đã chốt.
2. Xác định files/assets/data bị ảnh hưởng và contract phải giữ; chọn phương án ít thay đổi phù hợp.
3. Với behavior change, tạo regression/acceptance check phù hợp trước; không dựng harness lớn cho thay đổi nhỏ ít rủi ro.
4. Triển khai logic, lifecycle/cleanup, error paths và migration liên quan; không tự thêm package/abstraction.
5. Compile/typecheck theo project, tích hợp asset wiring khi có công cụ và scope; thiếu Editor vẫn làm source có thể xác minh.
6. Chạy checks phù hợp, review diff và cập nhật docs bền vững nếu behavior/architecture đổi trong phạm vi. Nếu có hồ sơ feature, sửa flow/contracts/source links và mốc đối chiếu tương ứng; dùng feature-docs khi có trong inventory và task cần. Không tạo hồ sơ mọi feature hoặc khởi động lại pipeline.

## Đầu ra và kiểm chứng

Thay đổi gì/vì sao → checks thực sự đã chạy/kết quả → Editor/device/wiring còn cần → rủi ro cụ thể. Không gọi source-only check là scene integration pass; không dừng ở đề xuất nếu phần thực thi đã được giao và khả thi.

## Sai lầm thường gặp

Cài dependency cho tiện; đổi serialized fields không migration; chỉ cleanup destroy nhưng object được pool; viết workaround khiến test pass mà bỏ nguyên nhân.
