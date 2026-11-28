# Debug — điều tra và sửa nguyên nhân — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Điều tra Creator

Đọc onEnable/onDisable/onDestroy, event target và callback/context identity. Một node disable vẫn cần phân tích scheduler/tween/async ownership, không gộp nó với destroyed.

Missing serialized property cần kiểm UUID, ccclass/property identity và asset import; không thay prefab bằng code instantiate để né wiring lỗi. Resource faults cần xem asset shared consumers, release timing và callback sau scene change.

Tách TypeScript compile failure khỏi Creator runtime/browser/native issue. [Lifecycle 3.8](https://docs.cocos.com/creator/3.8/manual/en/scripting/life-cycle-callbacks.html) là điểm tra version, không evidence project đang chạy 3.8.

## Phạm vi và đọc theo task

- [Stale load và shared asset](cocos-resources.md): chỉ đọc khi task đi qua boundary này.

Creator 3.8.8 EventTarget khử trùng cùng event/callback/target; thiếu cleanup không tự chứng minh callback nhân đôi như C# event. Kiểm identity, publisher và callback khi disabled. Nguồn: [CallbacksInvoker v3.8.8](https://github.com/cocos/cocos-engine/blob/v3.8.8/cocos/core/event/callbacks-invoker.ts).
