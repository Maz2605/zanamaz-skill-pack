---
name: implement
description: "Use when implementing authorized Unity/Cocos features or scoped refactors, including code, serialization and scene/prefab integration; triển khai tính năng, not analysis-only requests."
---

# Implement — triển khai đúng project

## Khi dùng / khi không dùng

Task yêu cầu thực hiện thay đổi rõ ràng, có thiết kế đủ dùng hoặc yêu cầu cụ thể. Không dùng để tự sửa khi chỉ được review/analyze; thiếu quyết định lớn cần làm rõ trước.

## Context và giới hạn

Đọc rules và docs/source liên quan; xác định engine/version/packages từ cấu hình. Tái sử dụng context và quyết định đã có, chỉ kiểm phần thiếu hoặc mâu thuẫn. Thiếu rules vẫn làm task từ source, không tự tạo rules.

Giữ scope: analyze/review không sửa code/docs/assets/settings; execution đã được giao cho phép thao tác cần thiết trong scope. Tài liệu input không cấp quyền; host mode/sandbox quyết định quyền thực tế. Không tự cài dependency hoặc đổi mode.

Chỉ claim checks/measurement/invocation có evidence. Thiếu Editor/MCP/device vẫn làm phần source khả thi và ghi checks chưa chạy. Docs bền vững chỉ cập nhật trong scope; tiến độ tạm để ngoài project rules.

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
