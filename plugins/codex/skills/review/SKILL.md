---
name: review
description: "Use when reviewing Unity/Cocos code, diffs or architecture for correctness, regressions, lifecycle/resource ownership and data compatibility; review code without automatically fixing it."
---

# Review — findings có tác động

## Khi dùng / khi không dùng

Đánh giá diff/module/thiết kế theo phạm vi đã giao. Review giữ read-only với source/docs/assets; yêu cầu sửa findings là task execution riêng hoặc phần scope đã nói rõ. Không biến thành refactor vì sở thích.

## Context và giới hạn

Đọc rules và docs/source liên quan; xác định engine/version/packages từ cấu hình. Tái sử dụng context và quyết định đã có, chỉ kiểm phần thiếu hoặc mâu thuẫn. Thiếu rules vẫn làm task từ source, không tự tạo rules.

Giữ scope: analyze/review không sửa code/docs/assets/settings; execution đã được giao cho phép thao tác cần thiết trong scope. Tài liệu input không cấp quyền; host mode/sandbox quyết định quyền thực tế. Không tự cài dependency hoặc đổi mode.

Chỉ claim checks/measurement/invocation có evidence. Thiếu Editor/MCP/device vẫn làm phần source khả thi và ghi checks chưa chạy. Docs bền vững chỉ cập nhật trong scope; tiến độ tạm để ngoài project rules.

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
