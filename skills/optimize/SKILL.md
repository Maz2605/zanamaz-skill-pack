---
name: optimize
description: "Use when investigating or improving measured Unity/Cocos frame time, allocations, memory, rendering, loading or build size; tối ưu with Analyze Only or authorized Optimize & Measure."
---

# Optimize — hiệu năng dựa trên phép đo

## Khi dùng / khi không dùng

Có mục tiêu performance hoặc yêu cầu xác định bottleneck. Analyze Only không sửa; Optimize & Measure thực thi trong scope. Không có baseline thì chưa kết luận cải thiện, vẫn có thể đọc source và lập measurement plan.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi docs liên quan và source thực tế. Xác định engine/version và packages từ cấu hình; không coi docs là sự thật khi chưa đối chiếu. Nếu chưa có rules, đọc cấu hình/source để làm task; không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Xác định metric/mục tiêu, platform/device, build configuration, version và workload.
2. Thu baseline hoặc nêu dữ liệu/tooling còn thiếu; giữ warmup/cache và vòng chơi có thể so sánh.
3. Định vị bottleneck qua profiler/trace/snapshot phù hợp; phân biệt source risk và hotspot đo được.
4. So phương án theo cost, gameplay fidelity, memory/CPU trade-off. Analyze Only dừng ở đề xuất; execution đổi từng yếu tố có thể quy kết.
5. Đo lại cùng điều kiện, xem correctness và regression; lưu kết quả liên quan nếu thuộc scope.

## Đầu ra và kiểm chứng

Metric và setup → baseline → evidence bottleneck → thay đổi/phương án → before/after và variance → giới hạn. Thiếu measurements ghi not-run và cách thu; không bịa phần trăm cải thiện hoặc suy FPS từ static code.

## Sai lầm thường gặp

Dùng Editor FPS đại diện device; gọi giảm một allocation là đã hết lag; pooling mọi thứ; so cold load với warm load; release shared asset để ép memory giảm.
