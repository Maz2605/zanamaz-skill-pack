# Hồ sơ feature — nội dung và cách duy trì

## Mục lục và hồ sơ

Ưu tiên cấu trúc project đã có. Khi chưa có, mục lục `docs/features/README.md` giữ bảng ngắn: feature, mô tả một câu, link hồ sơ, entry point chính. Không nhúng toàn bộ hồ sơ vào mục lục hoặc project rules. Chỉ cập nhật liên kết trong rules nếu việc đó thuộc yêu cầu; index vẫn dùng được mà không sửa AGENTS.md.

Mỗi hồ sơ đủ để tìm code và hiểu boundary, không thay source. Các mục hữu ích:

- Mục đích, hành vi hiện tại và phạm vi không bao phủ.
- Entry points: đường dẫn tương đối, class/symbol và trách nhiệm; line number chỉ là bổ sung dễ cũ.
- Flow chính: trigger → state → side effects/consumer → kết thúc; failure/async paths liên quan.
- Data/contracts, dependencies và ownership/lifetime; scene/prefab/config liên quan.
- Quyết định và constraints cần giữ, kèm lý do/nguồn nếu biết; không sáng tác rationale từ code.
- Điểm thường phải sửa và tác động cần kiểm tra; các checks thực sự đã chạy, cách kiểm lại và phần chưa kiểm.
- Mốc đối chiếu: ngày, commit nếu repo có Git, files/symbols đã kiểm và mismatch/chưa rõ.

Bỏ mục không áp dụng; không để placeholder giả thông tin. Feature nhỏ giữ một file. Chỉ tách file lớn theo boundary rõ ràng, có liên kết từ hồ sơ chính. Dùng ngôn ngữ tài liệu hiện có của project.

## Đọc và cập nhật có giới hạn

Một yêu cầu sửa reward không cần đọc toàn bộ docs UI. Từ index tìm reward, theo entry points tới producer và consumer trực tiếp. Nếu docs dẫn đường dẫn đã đổi, tìm symbol trong module liên quan rồi mở rộng khi cần; ghi lại link mới khi được giao cập nhật docs.

Docs nói unsubscribe ở disable nhưng source chỉ làm ở destroy: ghi hiện trạng và mismatch, cùng giới hạn runtime chưa kiểm. Không âm thầm sửa implementation. Date/commit trùng không chứng minh hồ sơ đầy đủ; commit khác cũng không có nghĩa mọi mục đều sai.

Sau thay đổi behavior, sửa đoạn flow/contracts/checks tương ứng và index nếu entry point hoặc tên feature đổi. Không chỉ nối thêm changelog khiến hai mô tả mâu thuẫn cùng tồn tại. Ghi trạng thái cuối hiện hành; spec/plan/history chỉ link khi cần giải thích quyết định. Không lưu secrets, dữ liệu người chơi hoặc logs nhạy cảm vào docs.

## Tự kiểm trước bàn giao

Kiểm tra đường dẫn/link và symbol còn tồn tại, flow có producer/consumer và cleanup phù hợp, facts tách khỏi suy đoán, không claim quá phạm vi đã đọc. Người ở phiên sau phải tìm được nơi bắt đầu và biết phần nào cần xác minh thêm.
