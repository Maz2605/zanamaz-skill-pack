# Optimize — hiệu năng dựa trên phép đo — reasoning chung

## Chọn phép đo

| Vấn đề | Đo chính | Cảnh giác |
|---|---|---|
| Hụt frame | Frame time distribution + CPU/GPU timeline | Average che spike; FPS không chỉ ra bottleneck |
| Allocation/GC | Allocation stacks, collections, retained heap | Temporary allocation khác retained memory |
| Loading | Cold/warm duration, I/O/decode/main-thread work | Cache và network làm lệch comparison |
| Rendering | Batches/draws, overdraw, CPU/GPU cost | Ít draw calls chưa chắc GPU nhanh hơn |
| Package size | Built output theo target, compression | Source size không bằng package size |

## Thiết kế thí nghiệm

Chạy cùng seed/scene/action sequence và số vòng. Warmup, thu nhiều mẫu, ghi thiết bị và cấu hình. Báo delta với noise; nếu không phân biệt khỏi variance thì chưa có kết luận.

Ví dụ popup memory tăng: phân biệt subscription retained, asset cache hợp lệ và allocator chưa trả OS. Snapshot cùng điểm sau nhiều vòng và xem owner/retainer trước sửa. Pooling có thể giảm churn nhưng tăng retained memory; không chọn chỉ vì thường được gọi “tối ưu”.

Sau thay đổi, kiểm interaction/reward/save correctness và memory peak; một metric tốt hơn không tự chứng minh toàn trải nghiệm tốt hơn.
