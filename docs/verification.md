# Kiểm chứng và giới hạn

## Release 1.1.0 — 2026-10-18

- Windows Python 3.12: 48 tests pass; gồm metadata source/package/ZIP/distribution, marketplace và phát hiện overlay Codex bị sửa.
- Lockfile 1.1.0 được kiểm tra bằng uv lock --check; validator xác nhận 9 skills.
- Root portable manifest và .codex-plugin/plugin.json dùng cùng identity/interface; GitHub tag workflow tạo release assets.
- Đây là bằng chứng đóng gói; giữ nguyên giới hạn Editor/device, native invocation và token của pilot bên dưới.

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

## Game Dev Skills authoring — 2026-10-18

- Source hiện có 9 skill thật và 36 references, validator đã xác nhận metadata/links hợp lệ.
- Windows Python 3.12: 44 tests pass, gồm real-source build/distribution, empty-source isolation và scenario/prompt checks.
- Lần chạy sandbox có Git local clone fail: MSYS NtCreateDirectoryObject trả 0xC0000022. Chạy lại cùng suite với quyền phù hợp pass; không skip test hoặc sửa builder để che lỗi.
- Production packages/distribution đã build local cho ba target, fixture_mode=false. Đây là static packaging, chưa publish.
- Model pilot: 32 responses và 2 focused reruns; [báo cáo và giới hạn](../evals/results/2026-10-18-pilot.md). Không đồng nhất với engine/device verification.

## Kết quả Phase 1 đã ghi nhận — 2026-10-18

- Windows: phiên bản 0.1.1 đã chạy lại đủ 38 tests, tất cả pass; gồm checksum/ZIP, build lặp,
  production identity, output safety, giữ output cũ khi rebuild lỗi và phát hiện
  package bị sửa. Git fixture tests cần quyền Git phù hợp với sandbox.
- GitHub CI Windows/Ubuntu và workflow chuẩn bị distribution đã được xác nhận chạy thành công.
- Codex CLI 0.160.0: fixture cài từ Git, enabled, phát hiện và gọi native skill
  thành công. Đây là bằng chứng đóng gói, chưa đánh giá chất lượng làm game.
- Claude Code/Gemini CLI: chưa kiểm chứng runtime do thiếu executable lúc audit.
- Tại thời điểm Phase 1 source chưa có skill chuyên môn; chưa có release production. Update/rollback,
  uninstall, desktop refresh và cài trên máy thứ hai chưa được kiểm chứng đầy đủ.

## Giới hạn

- Validator Markdown hỗ trợ tập cú pháp trong [hợp đồng skill](skill-guidelines.md),
  không toàn bộ CommonMark/HTML; không kiểm tra URL mạng hoặc anchor.
- Manifest chỉ được kiểm tra tĩnh theo hợp đồng tối thiểu, không full upstream JSON schema.
- Ownership marker là quy ước quản lý output, không phải security boundary.
- Chưa hỗ trợ nhiều tiến trình build đồng thời vào cùng output.
- Allowlist file không thay thế review secrets hoặc quyền phân phối nội dung.
- Evaluation mới chỉ bao phủ source-fixture pilot, chưa chứng minh chất lượng trên nhiều game hoặc phối hợp native trên cả ba runtime.
