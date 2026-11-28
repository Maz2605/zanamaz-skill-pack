# Cocos 3.8.8 — điều tra stale load và shared asset

Đọc khi asset biến mất ở consumer khác, callback apply sau đổi scene hoặc memory tăng. Trước patch lập timeline request → load → acquire/cache → consumer A/B → close → release. Xác định asset, bundle, dynamic references và registry project thực dùng.

| Symptom | Check phân biệt |
|---|---|
| A đóng làm B hỏng | Asset identity dùng chung? A force-release asset trong khi B vẫn giữ? |
| Close rồi view cũ cập nhật | Request/session ID và owner lifetime tại completion |
| Memory tăng | Cache policy hợp lệ hay ref giữ lại? Snapshot cùng workload, xem retainer |

Ví dụ hai preview load cùng texture: `assetManager.releaseAsset` ở close A là đường release cưỡng bức cần điều tra, không phải bằng chứng an toàn theo consumer count. Đừng thay bằng releaseAll. Đọc registry/addRef/decRef đang có trước chọn sửa; không tự thêm ref cho mọi load rồi thiếu nhánh release.

Hướng sửa theo owner: session guard trước apply, cân bằng mỗi dynamic reference thực sự đã acquire, và release kết quả không dùng theo API/registry hiện hành. Hủy request không chứng minh continuation sẽ không đến. Callback error, close trước load, reopen khác path và consumer B còn sống phải có check riêng.

Investigate Only trả timeline, source findings và hypothesis runtime; Fix chỉ khi task cho phép. Regression: A/B cùng path, A đóng B vẫn dùng; completion cũ không apply; lặp tương đương trước chụp memory. Không kết luận leak hoặc số byte đã giảm từ source.

Nguồn đối chiếu 2026-11-28: [release management 3.8](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html). Semantics manual release và reference counting cần xác minh theo patch/loader thật; docs không phải evidence runtime.
