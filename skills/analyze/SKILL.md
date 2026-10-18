---
name: analyze
description: "Use when analyzing existing Unity/Cocos systems or change impact, using feature docs first when available and source tracing when absent; phân tích hệ thống without modifying code or docs."
---

# Analyze — hiểu hệ thống đang có

## Khi dùng / khi không dùng

Dựng lại hệ thống từ source, không tự sửa code/assets/settings/docs. Yêu cầu sửa lỗi dùng debug; thiết kế mới dùng brainstorm.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi ưu tiên mục lục docs và hồ sơ feature liên quan trước khi đọc code. Theo quy ước project; nếu chưa rõ, tìm `docs/features/README.md`, docs feature/module và `docs/agent` liên quan. Không đọc toàn bộ docs mặc định. Docs định hướng phạm vi, source hiện tại xác minh kết luận. Không có docs thì đọc cấu hình/source như workflow cũ; không bắt tạo docs trước và không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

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
