# Cocos 3.8.8 — truy vết transform, camera và picking

## Khi đọc

Marker lệch, object biến mất, touch chọn sai actor hoặc task kết hợp HUD 2D với world 3D. Xác định patch 3.8.8, camera và hierarchy thật trước chọn API. Không áp hướng dẫn này cho Creator 2.x.

## Quyết định và evidence

| Boundary | Cần truy |
|---|---|
| Local/world | Nơi đọc position/worldPosition, nơi setPosition/setWorldPosition, transform của parent |
| World/HUD | Camera world projection → screen → không gian UI; UITransform, anchor và viewport liên quan |
| Visibility | Node layer và camera visibility, active state, clipping/frustum; tách khỏi physics mask |
| Picking | Input coordinate origin, camera tạo ray, PhysicsSystem hay PhysicsSystem2D và mask/max distance |

Ví dụ: parent dịch +5 và scale 3; target world x=8. Gán 8 vào local x tạo world x=29 trong trường hợp không rotation. Đây là space mismatch có thể chứng minh từ input, không phải bằng chứng runtime. Giải pháp cần xét marker nằm trong world hay HUD trước chọn world setter hoặc projection.

## Failure paths và kiểm chứng

Đọc reparent, camera switch, viewport resize và target bị destroy; không chỉ update happy path. Với nhiều camera, dựng bảng layer/visibility cho từng camera. Raycast physics không tự có cùng mask với rendering. Chỉ source thì ghi scene wiring, actual viewport và engine raycast chưa chạy.

Checks đề xuất: parent có translation/rotation/nonuniform scale, resize màn hình, object sau camera và layer bị loại. Đầu ra là input → phép đổi space → consumer, có file/symbol và boundary chưa quan sát.

Nguồn đối chiếu 2026-11-28: [coordinate systems 3.8](https://docs.cocos.com/creator/3.8/manual/en/concepts/scene/coord.html), [Node API 3.8](https://docs.cocos.com/creator/3.8/api/en/class/Node). Tra signature camera theo patch project trước viết code.
