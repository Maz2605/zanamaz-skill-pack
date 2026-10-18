# Analyze — hiểu hệ thống đang có — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Bản đồ phân tích

Tìm scene khởi động, ccclass/components và serialized properties; xem Node hierarchy/prefab khi có. Theo event target, callback identity và context; phân biệt disabled với destroyed.

Asset/bundle cần truy load/cache/use/release và mọi consumer. Scheduler/tween cần tìm owner khởi động và dừng khi đóng UI; async completion cần xét lifetime hiện tại. Không suy release call thành memory đã giảm.

Ghi rõ chưa xem wiring/chạy Creator. Đối chiếu [Creator lifecycle 3.8](https://docs.cocos.com/creator/3.8/manual/en/scripting/life-cycle-callbacks.html); không áp API này cho 2.x.
