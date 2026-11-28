# Cocos 3.8.8 — chia việc thay đổi loader/ownership

Dùng khi plan thay resource, bundle hoặc scene transition. Ghi owner table trước: request, loaded asset, cache, consumer, acquire và release. Không coi bundle unload là giải pháp mặc định.

Chia deliverable theo dependency: (1) session/ownership contract và test logic theo harness hiện có; (2) tích hợp registry/consumer và serialized properties; (3) Creator import/runtime scenario. Mỗi task có input/output và acceptance; không tạo task riêng chỉ để tạo thư mục.

Ví dụ A/B dùng chung texture: quyết định registry nào giữ ref, A.close giải phóng ref nào, B.close giải phóng ref cuối và request A hoàn tất muộn xử lý ra sao. Consumer mới không được đoán trách nhiệm release.

Failure paths gồm load error, close trước completion, scene đổi, reopen khác asset và partially acquired resources. Không thiết kế rollback bằng force release tài nguyên của consumer khác. Nếu thay loader contract, liệt kê caller/cache/data wiring đi cùng.

Checks: input cố định A/B cùng path; trace acquire/release theo session; runtime B vẫn hiển thị sau A.close. Logic mock không thay Creator import hoặc texture validity thật. Khi không có toolchain, ghi bước thu evidence; không bịa build command hay thêm test package.

Nguồn đối chiếu 2026-11-28: [release management 3.8](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html). Kiểm patch và loader implementation trước chốt interface/ref policy.
