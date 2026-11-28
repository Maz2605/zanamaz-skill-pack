# Cocos 3.8.8 — thiết kế world 3D và HUD 2D

Đọc khi thiết kế marker, picking hoặc camera flow trong game 3D/mixed. Nhận diện dimension theo subsystem, không theo một Canvas. Creator 3.8.8 là mốc; kiểm patch và cấu hình trước chọn API.

| Lựa chọn | Phù hợp | Đánh đổi cần chốt |
|---|---|---|
| Marker trong world | Cần depth/occlusion theo scene | Scale theo perspective, world position và camera visibility |
| Marker trên HUD | Kích thước UI ổn định | Project world qua đúng camera rồi đổi screen sang UI local |
| Picking bằng physics | Actor có collider phù hợp | Backend 2D/3D, masks, khoảng cách và hit priority |

Ví dụ actor 3D có health bar trên Canvas: giữ gameplay ở world, chọn HUD projection nếu UX cần kích thước cố định. Không gán worldPosition trực tiếp cho UI local position.

Chốt ownership khi actor bị pool, scene/camera đổi và UI đóng giữa request. Với object phía sau camera cần policy hide/clamp; với nhiều camera cần camera ưu tiên rõ. Không tạo hệ camera mới nếu project có flow dùng được.

Acceptance: marker bám actor khi parent transform thay đổi, resize không lệch, touch chọn đúng actor và target mất thì UI không giữ reference cũ. Chỉ thiết kế, chưa chứng minh scene chạy đúng.

Nguồn đối chiếu 2026-11-28: [coordinate systems 3.8](https://docs.cocos.com/creator/3.8/manual/en/concepts/scene/coord.html). Xác minh camera/viewport và UITransform API của patch project trước handoff.
