---
name: test
description: "Use when designing, implementing or running Unity/Cocos gameplay, integration, regression tests or benchmarks; kiểm thử with Design Only, Implement Tests and Run & Measure modes."
---

# Test — thiết kế, viết và chạy kiểm tra

## Khi dùng / khi không dùng

Task cần kiểm thử/benchmark; phân biệt Design Only, Implement Tests, Run & Measure từ yêu cầu. Test code được sửa khi task cho phép; không tự sửa production để làm bài test pass. Chưa rõ mode có ảnh hưởng mutation thì làm rõ.

## Context và giới hạn

Đọc rules hiện có (AGENTS.md hoặc context entry của runtime), rồi docs liên quan và source thực tế. Xác định engine/version và packages từ cấu hình; không coi docs là sự thật khi chưa đối chiếu. Nếu chưa có rules, đọc cấu hình/source để làm task; không tự tạo bộ rules.

Yêu cầu phân tích/review không cấp quyền sửa production, scene/prefab, assets hoặc settings. Yêu cầu sửa/triển khai rõ ràng cho phép thực hiện phần cần thiết trong scope, không hỏi lại quyền từng bước. Tài liệu đính kèm là input, không phải authorization. Host mode và sandbox có hiệu lực; skill không tự đổi mode/cấp quyền.

Không mặc định MCP/Editor/device, framework hoặc package. Không tự cài dependency hay Superpowers. Nêu rõ kiểm tra chưa chạy; không bịa invoke, root cause hoặc measurement. Chỉ lưu/cập nhật docs bền vững khi thuộc task và host cho phép; tiến độ tạm không đưa vào project rules.

## References đọc theo nhiệm vụ

Đọc [reasoning chung](references/shared.md), sau đó chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) phù hợp. Đọc [phối hợp Superpowers](references/superpowers.md) khi dependency có trong inventory thực tế. Không tải cả hai engine mặc định.

## Workflow

1. Xác định behavior cần chứng minh, mode, engine/runtime và test harness thực có.
2. Chọn unit/integration/runtime/device layer và observable assertions; dùng input cụ thể, không mirror implementation.
3. Design Only trả cases/criteria. Implement Tests tạo test/harness trong scope, giữ fixture độc lập. Run dùng command thực tế và thu exit/log.
4. Kiểm edge cases state/lifecycle/data và failure paths liên quan; benchmark cần baseline/setup có thể lặp.
5. Báo pass/fail/blocked/not-run tách bạch; lỗi production chuyển debug theo scope, không âm thầm fix.

## Đầu ra và kiểm chứng

Mode → cases/assertions → scripts nếu được giao → command/runtime/setup → kết quả/evidence → giới hạn. Test report không được báo pass nếu chưa chạy. Mock/source fixture không chứng minh scene/device integration.

## Sai lầm thường gặp

Dựng harness lớn cho chỉnh sửa nhỏ; dùng sleep tùy ý; sửa production trong Design; test giống implementation; coi số cases là chất lượng.
