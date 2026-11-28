# Cocos 3.8.8 — đo rendering 2D/3D và material cost

Dùng khi frame spike, shadow/overdraw hoặc material/animation churn. Ghi patch, pipeline, platform, GPU/device, build, warmup và workload. Phân biệt số liệu synthetic do đề bài cung cấp với capture từ thiết bị.

| Evidence | Quyết định thí nghiệm |
|---|---|
| GPU cao hơn CPU cùng capture | Kiểm pass cost, shadow, resolution/overdraw; chưa kết luận TypeScript cần tối ưu |
| CPU render submission cao | Kiểm culling/submission, material state và batching với trace |
| Material đổi ảnh hưởng nhiều object | Tìm shared asset hay instance; per-object effect có cần instance không? |
| Animation spike | Sampling/skinning/node count và transition lifetime theo profiler |

Ví dụ input synthetic CPU p50=26ms, GPU=11ms: ưu tiên kiểm main-thread timeline trong workload mẫu; chưa quy kết một hàm cụ thể. Thử thay một yếu tố được trace chỉ ra, giữ camera/action sequence/build; đo frame distribution và visual correctness. Chưa có after thì không claim tăng FPS.

Instance material có thể tăng chi phí state/draw; shared material mutation có thể đổi tất cả consumer. Không chọn clone mỗi frame hoặc giảm draw calls như mục tiêu duy nhất. Batching/instancing chỉ là giả thuyết cần kiểm pipeline/support và trace; chưa mở rộng custom pipeline.

Failure checks: effect bị ngắt, pooled renderer giữ state cũ, asset còn consumer khác. Ghi p50/p95, variance và memory peak cùng correctness; Editor FPS không thay native/device capture.

Với Animation/EventTarget trong 3.8.8, cùng event/callback/target được khử trùng. Thiếu off là đường giữ subscriber hoặc callback khi disabled; chỉ kết luận tích lũy khi có identity/owner khác và evidence tương ứng. Khi profile effect, đo dispatch count và lifetime thay vì suy callback nhân đôi từ số lần enable. Đối chiếu [CallbacksInvoker v3.8.8](https://github.com/cocos/cocos-engine/blob/v3.8.8/cocos/core/event/callbacks-invoker.ts).

Nguồn đối chiếu 2026-11-28: [material script](https://docs.cocos.com/creator/3.8/manual/en/material-system/material-script.html), [native profiler](https://docs.cocos.com/creator/3.8/manual/en/advanced-topics/profiler.html). Công cụ và instrumentation phải khớp patch/target.
