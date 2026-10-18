# Debug — điều tra và sửa nguyên nhân — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Điều tra Creator

Đọc onEnable/onDisable/onDestroy, event target và callback/context identity. Một node disable vẫn cần phân tích scheduler/tween/async ownership, không gộp nó với destroyed.

Missing serialized property cần kiểm UUID, ccclass/property identity và asset import; không thay prefab bằng code instantiate để né wiring lỗi. Resource faults cần xem asset shared consumers, release timing và callback sau scene change.

Tách TypeScript compile failure khỏi Creator runtime/browser/native issue. [Lifecycle 3.8](https://docs.cocos.com/creator/3.8/manual/en/scripting/life-cycle-callbacks.html) là điểm tra version, không evidence project đang chạy 3.8.
