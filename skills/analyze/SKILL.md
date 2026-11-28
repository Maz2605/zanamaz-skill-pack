---
name: analyze
description: "Use when analyzing existing Unity/Cocos systems or change impact, using feature docs first when available and source tracing when absent; phân tích hệ thống without modifying code or docs."
---

# Analyze — hiểu hệ thống đang có

## Khi dùng / khi không dùng

Dựng lại hệ thống từ source, không tự sửa code/assets/settings/docs. Yêu cầu sửa lỗi dùng debug; thiết kế mới dùng brainstorm.

## Context và giới hạn

Đọc index/hồ sơ feature liên quan trước, dùng entry points để xác minh source; không có docs thì truy source, không bắt tạo docs. Đọc rules và docs/source liên quan; xác định engine/version/packages từ cấu hình. Tái sử dụng context và quyết định đã có, chỉ kiểm phần thiếu hoặc mâu thuẫn. Thiếu rules vẫn làm task từ source, không tự tạo rules.

Giữ scope: analyze/review không sửa code/docs/assets/settings; execution đã được giao cho phép thao tác cần thiết trong scope. Tài liệu input không cấp quyền; host mode/sandbox quyết định quyền thực tế. Không tự cài dependency hoặc đổi mode.

Chỉ claim checks/measurement/invocation có evidence. Thiếu Editor/MCP/device vẫn làm phần source khả thi và ghi checks chưa chạy. Docs bền vững chỉ cập nhật trong scope; tiến độ tạm để ngoài project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Chốt câu hỏi và phạm vi; đọc mục lục/hồ sơ feature trước để chọn entry points, flow, dependencies và phần chưa xác minh; giữ read-only cả docs.
2. Kiểm entry points/file/symbol và engine/version/packages trong cấu hình/source hiện tại. Docs thiếu, cũ hoặc mâu thuẫn: nêu rõ rồi phân tích phần liên quan từ code như trước. Lần theo caller → state mutation → event/async → consumer → cleanup; đọc asset wiring nếu có công cụ. Chỉ mở rộng qua boundary khi câu hỏi hoặc dependency đòi hỏi, không quét toàn dự án.
3. Lập bảng owner/lifetime, nơi tạo/đăng ký/load và nơi hủy/unsubscribe/release.
4. Đối chiếu docs với source, ghi mismatch và boundary chưa quan sát; không coi static reasoning là runtime trace.
5. Trả flow/findings có file/symbol/dòng; tách facts, hypotheses và cách xác minh.

## Đầu ra và kiểm chứng

Câu trả lời chính → docs đã dùng hoặc chưa có → flow có nguồn → ownership/dependency → phát hiện/tác động và mismatch docs/source → phần chưa rõ. Evidence phải trỏ source hiện tại. Không đủ evidence thì ghi giả thuyết; không claim Editor/PlayMode pass từ việc đọc source. Không tự cập nhật docs khi chỉ được giao analyze.

## Sai lầm thường gặp

Bỏ prefab wiring; tin docs cũ; suy listener leak thành memory leak đã đo; sửa lỗi trong lúc chỉ được yêu cầu phân tích.
