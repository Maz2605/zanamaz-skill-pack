# Kiểm chứng và giới hạn

## Kiểm tra trước release

```powershell
uv sync --locked
uv run gat validate
uv run pytest
```

Build package/distribution theo [quy trình release](release-process.md). Đối chiếu
checksum, version, source commit và fixture_mode trước khi phân phối.

Kiểm tra riêng từng runtime: chấp nhận manifest, cài package, phát hiện skill và
gọi skill. Ghi phiên bản runtime, package/ref và bằng chứng theo
[mẫu báo cáo](runtime-evidence.template.json). `gat smoke` chỉ kiểm tra sơ bộ;
exit code 0 không chứng minh cài đặt hoặc gọi skill thành công.

## Kết quả đã ghi nhận — 2026-10-18

- Windows: phiên bản 0.1.1 đã chạy lại đủ 38 tests, tất cả pass; gồm checksum/ZIP, build lặp,
  production identity, output safety, giữ output cũ khi rebuild lỗi và phát hiện
  package bị sửa. Git fixture tests cần quyền Git phù hợp với sandbox.
- GitHub CI Windows/Ubuntu và workflow chuẩn bị distribution đã được xác nhận chạy thành công.
- Codex CLI 0.160.0: fixture cài từ Git, enabled, phát hiện và gọi native skill
  thành công. Đây là bằng chứng đóng gói, chưa đánh giá chất lượng làm game.
- Claude Code/Gemini CLI: chưa kiểm chứng runtime do thiếu executable lúc audit.
- Source chưa có skill chuyên môn; chưa có release production. Update/rollback,
  uninstall, desktop refresh và cài trên máy thứ hai chưa được kiểm chứng đầy đủ.

## Giới hạn

- Validator Markdown hỗ trợ tập cú pháp trong [hợp đồng skill](skill-guidelines.md),
  không toàn bộ CommonMark/HTML; không kiểm tra URL mạng hoặc anchor.
- Manifest chỉ được kiểm tra tĩnh theo hợp đồng tối thiểu, không full upstream JSON schema.
- Ownership marker là quy ước quản lý output, không phải security boundary.
- Chưa hỗ trợ nhiều tiến trình build đồng thời vào cùng output.
- Allowlist file không thay thế review secrets hoặc quyền phân phối nội dung.
- Chưa có evaluation chất lượng skill hoặc phối hợp toolkit với Superpowers.
