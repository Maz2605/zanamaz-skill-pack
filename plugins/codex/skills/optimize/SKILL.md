---
name: optimize
description: "Use when investigating or improving measured Unity/Cocos frame time, allocations, memory, rendering, loading or build size; tối ưu with Analyze Only or authorized Optimize & Measure."
---

# Optimize — hiệu năng dựa trên phép đo

## Khi dùng / khi không dùng

Có mục tiêu performance hoặc yêu cầu xác định bottleneck. Analyze Only không sửa; Optimize & Measure thực thi trong scope. Không có baseline thì chưa kết luận cải thiện, vẫn có thể đọc source và lập measurement plan.

## Context và giới hạn

Đọc rules và docs/source liên quan; xác định engine/version/packages từ cấu hình. Tái sử dụng context và quyết định đã có, chỉ kiểm phần thiếu hoặc mâu thuẫn. Thiếu rules vẫn làm task từ source, không tự tạo rules.

Giữ scope: analyze/review không sửa code/docs/assets/settings; execution đã được giao cho phép thao tác cần thiết trong scope. Tài liệu input không cấp quyền; host mode/sandbox quyết định quyền thực tế. Không tự cài dependency hoặc đổi mode.

Chỉ claim checks/measurement/invocation có evidence. Thiếu Editor/MCP/device vẫn làm phần source khả thi và ghi checks chưa chạy. Docs bền vững chỉ cập nhật trong scope; tiến độ tạm để ngoài project rules.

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
