# Permissions và an toàn

Rules/skills là instructions, không phải sandbox hoặc quyền truy cập hệ điều hành.
Tôn trọng phạm vi user đã giao; không xin phép lại thao tác đã được giao rõ ràng.
Các bước mở rộng phạm vi, destructive Git hoặc phát hành ra ngoài cần căn cứ riêng.

Base không sửa cấu hình agent, không đăng nhập, không cài plugin tự động. Build
chỉ ghi output quản lý; không thay Scene/Prefab, .meta, GUID/UUID hoặc source game.
Runtime smoke chỉ chạy --version; các bước cài/gọi model được kiểm tra riêng.

Thiết lập sandbox/approvals bằng cơ chế chính thức của Codex/Claude/Gemini. Không
dùng prompt làm hàng rào duy nhất. Không bypass confirmation hoặc thêm token vào repo.
Trước chia sẻ cần review secrets và quyền sở hữu nội dung; allowlist không phải
secret scanner và CI pass không xác nhận nội dung có thể phát hành công khai.
