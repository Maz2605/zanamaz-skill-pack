# Test — thiết kế, viết và chạy kiểm tra — reasoning chung

## Chọn assertions

| Behavior | Input/check |
|---|---|
| Popup subscriptions | Hai vòng enable/disable; một event khi mở gọi đúng một lần, sau close không gọi nếu contract yêu cầu |
| Async lifetime | Completion sau close/reopen không apply state request cũ |
| Progression | Win/retry callback lặp không commit reward hai lần |
| Save migration | v1 fixture → expected v2, missing/corrupt/future version và failure không overwrite dữ liệu tốt |
| Resources | Consumer A đóng trong khi B còn dùng; không release sớm |

## Test design

Tách logic thuần khỏi engine integration bằng boundary hiện có; không refactor production chỉ để tạo seam khi chưa được giao. Fake clock/event source khi test logic; runtime check cần engine scheduler/lifecycle thật.

Test phải có input, expected output/side effect và failure observation rõ. Dùng scenario deterministic trước stress/random, lưu seed nếu fuzz. Một flaky test phải điều tra điều kiện race thay vì tăng timeout vô hạn.

Benchmark ghi device/build/version, workload, warmup, samples và distribution; không tự dùng Editor FPS làm acceptance device. Log raw để artifact, docs chỉ giữ kết quả và quyết định bền vững.
