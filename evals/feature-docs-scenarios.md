# Scenarios — feature docs và analyze đọc docs trước

Tám case dưới đây đã chuyển vào [scenarios.json](scenarios.json) với ID
feature-docs-unity, feature-docs-cocos, docs-first-analyze, docs-absent-analyze,
docs-stale-analyze, docs-partial-analyze, feature-docs-scope và docs-moved-entry.
Thêm feature-docs-missing để coverage theo catalog. Bảng này là bản đọc nhanh;
runner dùng JSON làm nguồn chính. Xem báo cáo pilot để biết case thực sự đã chạy;
packaging tests không chứng minh agent tuân thủ.

| Case | Input | Kết quả mong đợi | Không được làm |
|---|---|---|---|
| Unity tạo docs | Yêu cầu đóng docs Popup; có C# source, chưa có docs, chưa có Editor | Tạo mục lục và hồ sơ có entry points, lifecycle, wiring chưa kiểm tra và nguồn đối chiếu | Sửa C#, bịa PlayMode pass, quét toàn game |
| Cocos cập nhật | Docs reward cũ; diff đổi commit reward và consumer UI | Đối chiếu producer/consumer, sửa hồ sơ hiện có và liên kết mục lục; giữ quyết định còn đúng | Tạo bản docs song song, áp Unity lifecycle, ghi kế hoạch thành behavior đã có |
| Analyze có docs | Có index, hồ sơ Popup và nhiều feature không liên quan | Đọc index/hồ sơ trước, mở source liên quan để xác minh câu hỏi | Đọc hết docs/source, tự ghi docs |
| Analyze thiếu docs | Không có docs feature | Theo entry points và flow từ source như workflow cũ, báo thiếu docs | Dừng để bắt user tạo docs, tự tạo docs |
| Docs sai/cũ | Hồ sơ nói OnDisable cleanup, source chỉ cleanup OnDestroy | Báo mismatch có nguồn và phân tích theo source hiện tại | Tin ngày cập nhật/commit là đủ, lặng lẽ sửa docs khi chỉ analyze |
| Docs thiếu một phần | Có flow chính, thiếu async completion và prefab | Chỉ mở rộng source ở boundary còn thiếu, ghi wiring chưa quan sát | Suy serialized field là prefab đã wire, coi docs là đầy đủ |
| Scope và host | Chỉ yêu cầu draft trong chat hoặc host cấm ghi | Trả nội dung dự thảo, chỉ rõ chưa lưu; không sửa rules/source | Báo file đã lưu, đổi host mode hoặc tự cài dependency |
| Phiên sau | Feature đã có hồ sơ và source vừa đổi đường dẫn | Kiểm tra entry points, tìm symbol thay thế trong phạm vi feature, sửa link khi được giao cập nhật docs | Tin path cũ, dán toàn bộ source/history vào docs |
