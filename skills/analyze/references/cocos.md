# Analyze — hiểu hệ thống đang có — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Bản đồ phân tích

Tìm scene khởi động, ccclass/components và serialized properties; xem Node hierarchy/prefab khi có. Theo event target, callback identity và context; phân biệt disabled với destroyed.

Asset/bundle cần truy load/cache/use/release và mọi consumer. Scheduler/tween cần tìm owner khởi động và dừng khi đóng UI; async completion cần xét lifetime hiện tại. Không suy release call thành memory đã giảm.

Ghi rõ chưa xem wiring/chạy Creator. Đối chiếu [Creator lifecycle 3.8](https://docs.cocos.com/creator/3.8/manual/en/scripting/life-cycle-callbacks.html); không áp API này cho 2.x.

## Phạm vi và đọc theo task

- [Transform/camera/picking 3D](cocos-spatial.md): chỉ đọc khi task đi qua boundary này.

Creator 3.8.8 EventTarget khử trùng cùng event/callback/target; thiếu cleanup không tự chứng minh callback nhân đôi như C# event. Kiểm identity, publisher và callback khi disabled. Nguồn: [CallbacksInvoker v3.8.8](https://github.com/cocos/cocos-engine/blob/v3.8.8/cocos/core/event/callbacks-invoker.ts).
