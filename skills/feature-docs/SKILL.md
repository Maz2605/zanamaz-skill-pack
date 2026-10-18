---
name: feature-docs
description: "Use when creating or updating durable documentation for an existing Unity/Cocos feature, đóng docs tính năng hoặc bàn giao context cho phiên sau; not analysis-only requests or implementation planning."
---

# Feature Docs — đóng và cập nhật hồ sơ tính năng

## Khi dùng / khi không dùng

Đóng tài liệu mô tả feature đang có để phiên sau tìm đúng entry points và chỉ đọc phần liên quan. Dùng khi người dùng yêu cầu tạo/cập nhật docs, hoặc cập nhật docs thuộc scope thay đổi đã giao. Phân tích chỉ đọc dùng analyze; spec/plan cho behavior chưa triển khai không thay thế hồ sơ hiện trạng.

## Context và giới hạn

Đọc rules và quy ước tài liệu hiện có trước. Chỉ ghi docs trong phạm vi task và khi host cho phép; không sửa production code, scene/prefab, settings hoặc tự thêm project rules. Yêu cầu đóng docs đã cho phép tạo/cập nhật tài liệu liên quan, không cần hỏi lại từng file. Host cấm ghi hoặc user chỉ yêu cầu draft: trả nội dung trong chat và nói rõ chưa lưu.

Không coi docs là sự thật khi chưa đối chiếu source. Không tự cài dependency, yêu cầu MCP/Editor hoặc quét toàn dự án. Thiếu source cần thiết thì ghi phần chưa xác minh và chỉ hỏi thông tin ảnh hưởng kết luận. Không bịa runtime, measurement hay trạng thái đã hoàn thành.

## References đọc theo nhiệm vụ

Đọc [cấu trúc và cập nhật hồ sơ](references/shared.md), rồi chỉ [Unity C#](references/unity.md) hoặc [Cocos Creator TypeScript](references/cocos.md) liên quan. Đọc [phối hợp Superpowers](references/superpowers.md) nếu dùng workflow đó.

## Workflow

1. Chốt feature/câu hỏi và phạm vi docs từ yêu cầu; tìm mục lục và hồ sơ hiện có trước khi mở code. Tái sử dụng đường dẫn/quy ước project, không tạo hai nguồn mô tả cùng feature.
2. Chưa có quy ước: dùng `docs/features/README.md` làm mục lục và `docs/features/<feature-name>.md` làm hồ sơ. Chỉ tạo tài liệu cho feature được giao; không tạo placeholders cho cả game.
3. Dùng docs để chọn entry points; kiểm tra file/symbol còn tồn tại, config/version và flow liên quan trong source. Lần theo caller → state/event/async → consumer → cleanup; chỉ mở rộng khi có dependency hoặc boundary chưa trả lời được.
4. Khi cập nhật, dùng diff/commit nếu có để khoanh vùng rồi đối chiếu source hiện tại và contracts bị ảnh hưởng. Sửa nội dung cũ tại chỗ, giữ quyết định còn đúng; loại thông tin hết hiệu lực và cập nhật các hồ sơ trực tiếp bị tác động nếu thuộc scope.
5. Ghi hiện trạng, nguồn và phần chưa xác minh theo reference chung. Đánh dấu docs/source mismatch; source hiện tại làm căn cứ mô tả implementation, còn khác biệt với quyết định đã duyệt phải ghi rõ thay vì tự hợp thức hóa. Không biến đề xuất thành behavior đang chạy.
6. Cập nhật mục lục để phiên sau tìm được hồ sơ; kiểm tra links, file/symbol và tính nhất quán. Ghi ngày đối chiếu, commit nếu có và phạm vi source đã kiểm; không dùng mốc này thay thế xác minh.

## Đầu ra và kiểm chứng

Nêu file docs đã tạo/sửa, feature đã bao phủ, source đã đối chiếu và giới hạn còn lại. Link tương đối trong docs phải trỏ đúng từ vị trí tài liệu. Chỉ claim runtime/wiring đã kiểm khi thực sự có evidence. Không chạy engine/build chỉ để xác nhận chỉnh sửa Markdown; kiểm tra nội dung và links tương xứng.

## Sai lầm thường gặp

Dán toàn bộ code hoặc nhật ký chat; tạo plan thay hồ sơ hiện trạng; viết tài liệu cho mọi feature; tin docs cũ; cập nhật ngày nhưng chưa kiểm source; tự sửa code cho khớp tài liệu.
