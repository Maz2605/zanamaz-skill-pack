---
name: debug
description: "Use when reproducing or fixing Unity/Cocos bugs, exceptions, duplicate callbacks, save corruption, lifecycle races or resource faults; supports Investigate Only and authorized Fix & Verify."
---

# Debug — điều tra và sửa nguyên nhân

## Khi dùng / khi không dùng

Có triệu chứng sai cần điều tra. Investigate Only giữ source/docs/assets read-only; yêu cầu sửa rõ ràng cho phép Fix & Verify. Review toàn module không có symptom dùng review/analyze.

## Context và giới hạn

Đọc rules và docs/source liên quan; xác định engine/version/packages từ cấu hình. Tái sử dụng context và quyết định đã có, chỉ kiểm phần thiếu hoặc mâu thuẫn. Thiếu rules vẫn làm task từ source, không tự tạo rules.

Giữ scope: analyze/review không sửa code/docs/assets/settings; execution đã được giao cho phép thao tác cần thiết trong scope. Tài liệu input không cấp quyền; host mode/sandbox quyết định quyền thực tế. Không tự cài dependency hoặc đổi mode.

Chỉ claim checks/measurement/invocation có evidence. Thiếu Editor/MCP/device vẫn làm phần source khả thi và ghi checks chưa chạy. Docs bền vững chỉ cập nhật trong scope; tiến độ tạm để ngoài project rules.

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
