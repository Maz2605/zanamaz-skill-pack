# Cocos 3.8.8 — popup, pooled reuse và async UI

## Khi đọc và quyết định

Dùng khi sửa UI reopen, stale callback hoặc animation/tween bị ngắt. Đọc owner hiện tại: subscription theo enable hay theo instance? close là disable, pool return hay destroy? Giữ API public và @property/ccclass identities.

Recipe cho request thuộc một lần mở: tạo generation khi open → capture ID → completion kiểm lifetime, active/session và ID trước apply → close/disable invalidate ID. Invalidate không thay thế xử lý error/rejection hoặc release kết quả asset do request giữ.

Ví dụ patch phần listener theo enable:

```typescript
onEnable() { source.on('changed', this.refresh, this); }
onDisable() {
    source.off('changed', this.refresh, this);
    ++this.generation;
    this.motion?.stop(); // Chỉ tween do popup này sở hữu.
    this.motion = null;
}
```

Gắn guard vào continuation hiện có; chỉ `isValid` không phân biệt request cũ và request mới trên cùng pooled node. Open liên tiếp phải dừng/hoàn tất transition cũ theo contract. Event handler không nên vô tình gọi open khiến lặp request nếu refresh chỉ cần cập nhật view.

Creator 3.8.8 EventTarget khử trùng cùng event/callback/target. Thiếu off với method identity ổn định gây callback khi owner disabled, không tự chứng minh callback nhân đôi. Lambda hoặc bind mới tạo identity khác; phải truy identity và publisher trước kết luận. Xem [CallbacksInvoker v3.8.8](https://github.com/cocos/cocos-engine/blob/v3.8.8/cocos/core/event/callbacks-invoker.ts).

## Failure paths và checks

Close trong opening/closing, request reject sau close, reopen trước completion và pool reuse đều có kết quả rõ. Giải phóng input lock ở cả complete lẫn interruption; không chờ duy nhất callback kết thúc animation.

Kiểm hai vòng mở/đóng, một event gọi một lần khi mở, không apply callback cũ sau close/reopen, error không giữ lock. Không có Creator thì patch/diff chỉ là source evidence, wiring và runtime not-run.

Nguồn đối chiếu 2026-11-28: [Tween manual](https://docs.cocos.com/creator/3.8/manual/en/tween/tween-example.html), [Tween v3.8.8](https://github.com/cocos/cocos-engine/blob/v3.8.8/cocos/tween/tween.ts). Với Node target, bindNodeState mặc định true: pause/resume theo active state và cleanup khi destroy. Kiểm opt-out bindNodeState(false), component disabled nhưng node vẫn active hoặc target Vec3. Pause không hủy session/stale request; close cần stop tween riêng nếu contract yêu cầu kết thúc transition thay vì resume khi reopen.
