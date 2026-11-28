# Cocos 3.8.8 — review physics 2D và 3D

Dùng khi collider không nhận hit, mask sai hoặc project mixed. Trước finding, xác định backend và component thật. `Collider2D`/`RigidBody2D`/`PhysicsSystem2D` khác `Collider`/`RigidBody`/`PhysicsSystem`; một project có thể dùng cả hai ở subsystem khác nhau.

| Review boundary | Evidence cần có |
|---|---|
| Callback | 2D Contact2DType hay 3D collision/trigger event, signature và backend hỗ trợ |
| Filtering | Group/mask hai phía, collision matrix, body type và trigger state |
| Lifetime | on/off dùng cùng callback identity và context qua enable/disable/pooling |
| Rendering | Camera visibility/node layer chỉ liên quan nhìn thấy; không thay physics filters |

Ví dụ kiểm cặp hợp lệ: group A=1 mask A=4, group B=4 mask B=1 thì cả hai phép AND đều khác 0; filtering cho phép cặp, vẫn cần kiểm backend/body/trigger và overlap. Không mặc định mọi lỗi callback đều do mask.

Handler ổn định đăng ký và gỡ bằng cùng method/context cho lifetime đã chọn. Kiểm nguồn event và signature từ collider thực tế; rendering visibility không thay physics filters.

Checks đề xuất: bật/tắt hai vòng, overlap thật, trigger và collision riêng, body/static/backend conditions và matrix hai chiều. Findings có source, trigger và tác động; không tự sửa hoặc claim runtime pass.

Nguồn đối chiếu 2026-11-28: [3D events](https://docs.cocos.com/creator/3.8/manual/en/physics/physics-event.html), [groups/masks](https://docs.cocos.com/creator/3.8/manual/en/physics/physics-group-mask.html), [Contact2DType](https://docs.cocos.com/creator/3.8/api/en/variable/Contact2DType). Không áp API Creator 3.8 cho 2.x.
