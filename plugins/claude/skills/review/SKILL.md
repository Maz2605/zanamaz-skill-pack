---
name: review
description: "Use when reviewing Unity/Cocos code, diffs or architecture for correctness, regressions, lifecycle/resource ownership and data compatibility; review code without automatically fixing it."
---

# Review — findings có tác động

## Khi dùng / khi không dùng

Đánh giá diff/module/thiết kế theo phạm vi đã giao. Review giữ read-only với source/docs/assets; yêu cầu sửa findings là task execution riêng hoặc phần scope đã nói rõ. Không biến thành refactor vì sở thích.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi docs liên quan và source thực tế. Xác định engine/version và packages từ cấu hình; không coi docs là sự thật khi chưa đối chiếu. Nếu chưa có rules, đọc cấu hình/source để làm task; không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Đọc mục tiêu thay đổi, rules và diff/source liên quan; xác định behavior/contracts phải giữ.
2. Theo caller, lifecycle, state/data và resource ownership; đọc cả context ngoài dòng diff cần thiết.
3. Kiểm regression paths: retry/reopen, scene transition, async completion, save migration, prefab references.
4. Phân biệt bug có thể chứng minh, rủi ro cần xác minh và style preference; ưu tiên correctness.
5. Báo findings có vị trí, trigger, tác động và đề xuất; không tự sửa hoặc chạy destructive tests.

## Đầu ra và kiểm chứng

Findings trước: mức độ, file/dòng, điều kiện kích hoạt, tác động và hướng sửa. Sau đó assumptions và checks đã/chưa chạy. Không có findings thì nói trong phạm vi đã đọc, nêu residual risk; không khẳng định toàn project không lỗi.

## Sai lầm thường gặp

Chỉ review changed lines; bịa perf findings không có trace; đổi conventions để hợp sở thích; tự fix vì thấy lỗi nhỏ; coi không có findings là runtime pass.
