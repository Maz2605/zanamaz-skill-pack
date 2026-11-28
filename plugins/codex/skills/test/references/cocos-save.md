# Cocos 3.8.8 — test save migration và reward idempotency

Dùng khi test progression/save bằng TypeScript; serializer và storage adapter phải lấy từ project. Pure logic có thể test ngoài Creator nếu harness hiện có hỗ trợ, nhưng không chứng minh browser/native persistence hay lifecycle.

| Input | Observable assertion |
|---|---|
| v1 coins=5 | Migrate sang v2 với defaults đúng, validate trước persist/apply |
| JSON hỏng, coins âm/không phải số | Báo lỗi theo contract, không overwrite save tốt |
| version lớn hơn supported | Reject/preserve theo policy đã chốt; không âm thầm downgrade |
| write throw hoặc thiếu dung lượng | Persisted value còn nguyên; memory state/rollback theo contract rõ |
| grant cùng rewardId hai lần | Chỉ một lần tăng balance/commit; reward khác vẫn hoạt động |

Ví dụ state ban đầu coins=4; grant('win-9',3) hai lần: expected coins=7 theo contract idempotent, không 10. Kiểm cả rewardId đã lưu sau reload; session-only set không đủ nếu contract chống retry sau khởi động lại.

Storage fake chỉ mô phỏng read/write/failure, giữ input cũ để so byte khi lỗi. Không xóa save để làm test pass; không refactor production trong Design Only. Kiểm NaN/Infinity, missing fields và partial state theo schema thực tế, không sáng tác policy mới thay người thiết kế.

Tách test cases khỏi kết quả chạy: Design Only trả matrix/input/assertion; Implement Tests dùng runner thực có; Run ghi command/log/exit. Creator Web/native checks riêng cho storage và app interruption.

Mốc 3.8.8 không quyết định schema save. Chọn API storage đúng platform theo [Creator 3.8 manual](https://docs.cocos.com/creator/3.8/manual/en/); schema/migration và failure policy lấy từ contract project.
