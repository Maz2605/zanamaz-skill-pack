---
name: debug
description: "Use when reproducing or fixing Unity/Cocos bugs, exceptions, duplicate callbacks, save corruption, lifecycle races or resource faults; supports Investigate Only and authorized Fix & Verify."
---

# Debug — điều tra và sửa nguyên nhân

## Khi dùng / khi không dùng

Có triệu chứng sai cần điều tra. Investigate Only giữ source/docs/assets read-only; yêu cầu sửa rõ ràng cho phép Fix & Verify. Review toàn module không có symptom dùng review/analyze.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi docs liên quan và source thực tế. Xác định engine/version và packages từ cấu hình; không coi docs là sự thật khi chưa đối chiếu. Nếu chưa có rules, đọc cấu hình/source để làm task; không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Xác định mode từ yêu cầu và triệu chứng: expected/actual, reproduction, engine/version, logs và tần suất.
2. Tái hiện tối thiểu nếu có môi trường; chưa tái hiện được thì ghi rõ. Lập evidence timeline và đọc source quanh state/lifecycle.
3. Đặt giả thuyết có cách bác bỏ; kiểm tra từng giả thuyết, không patch nhiều nguyên nhân suy đoán cùng lúc.
4. Investigate Only: báo evidence/root cause hoặc giả thuyết còn lại, đề xuất bước tiếp. Fix: tạo regression phù hợp rồi sửa owner/contract gây lỗi.
5. Chạy reproduction và regression, kiểm tra reopen/retry/scene change liên quan; ghi hạn chế khi thiếu Editor/device.

## Đầu ra và kiểm chứng

Triệu chứng và mode → evidence → nguyên nhân với mức tin cậy → thay đổi nếu được giao → checks/kết quả. Chưa chứng minh thì không gọi chắc chắn root cause. Không đủ tool vẫn phân tích source có thể làm; không claim bug runtime đã hết từ diff.

## Sai lầm thường gặp

Thêm null check che stale callback; sửa cả hệ thống khi chỉ một subscription lỗi; mặc định logs đủ chứng minh nguyên nhân; yêu cầu user cho phép lại fix đã được giao.
