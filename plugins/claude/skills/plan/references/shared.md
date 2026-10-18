# Plan — kế hoạch triển khai game — reasoning chung

## Task và handoff

Một task cần có deliverable có thể chấp nhận hoặc bác bỏ độc lập. Không chia “tạo thư mục”, “viết config” thành task riêng nếu chúng chỉ phục vụ cùng deliverable. Mỗi task nêu consumer/producer, không để implementer đoán tên API hoặc schema đã quyết định.

Ví dụ popup: (1) sửa subscription ownership và regression; (2) tích hợp transition cancellation với UI hiện có; (3) wiring/check tương tác scene nếu thay đổi cần asset. Không thêm hai bước cuối khi task chỉ cần gỡ listener.

Save v1→v2: pin input cũ và expected output, quyết định unknown/corrupt/future-version handling; viết migration trước đổi consumer. Xác định cách tránh ghi đè save tốt khi migrate thất bại.

## Checklist plan

- Có thao tác không thể làm khi thiếu Editor/device không? Ghi bước thủ công và evidence cần thu.
- Có destructive migration không? Nêu compatibility/rollback phù hợp dữ liệu.
- Có async/state/lifetime edge case không? Gắn check vào task sở hữu code.
- Có thay đổi public contract không? Chỉ rõ caller/data/assets cần đi cùng.
- Không cần test code cho tài liệu đơn giản; dùng kiểm tra link/diff tương xứng.
