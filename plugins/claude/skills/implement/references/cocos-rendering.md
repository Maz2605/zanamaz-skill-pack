# Cocos 3.8.8 — animation interruption và material ownership

Dùng khi sửa effect/animation hoặc per-object material trong gameplay 3D. Xác định Animation/SkeletalAnimation/tween thực dùng, material shared hay instance và lifetime của pooled component.

Chọn semantics trước patch: animation complete, stop, disable và scene exit là các đường riêng. Dùng handler identity ổn định; cleanup cùng event/context. Input lock phải được giải phóng cả khi clip bị ngắt, không chỉ FINISHED. Nếu mở effect mới, completion cũ không được kết thúc session mới.

Ví dụ pulse chỉ đổi màu một actor: đọc `getSharedMaterial` hiện tại có đang mutate asset dùng chung không. Nếu cần per-renderer material, lấy instance một lần theo lifecycle phù hợp và giữ reference; không tạo instance trong update. Phục hồi state khi pool reuse và cleanup theo ownership thực tế, không destroy shared asset.

Failure paths: clip không tồn tại, animation null, close trong transition, disable rồi enable hai vòng và hai renderer cùng material gốc. Patch theo convention project, không tự thêm animation framework hay render pipeline.

Checks: A pulse không đổi B nếu contract per-object; close luôn unlock; reopen không nhân listener; callback cũ không apply. Source diff không chứng minh Creator import, shader property hoặc batching đã đúng.

Nguồn đối chiếu 2026-11-28: [animation events](https://docs.cocos.com/creator/3.8/manual/en/animation/animation-component.html), [material instances](https://docs.cocos.com/creator/3.8/manual/en/material-system/material-script.html). Kiểm patch và shader property thực tế; không mặc định stop phát FINISHED.
