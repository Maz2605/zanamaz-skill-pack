# Bằng chứng Phase 1

Ngày kiểm tra: **2026-10-18**, Windows. Python 3.12.13, uv 0.11.7, pytest 8.4.2.

## Kết quả đã chạy

| Kiểm tra | Kết quả |
|---|---|
| uv sync --locked --offline | Thành công từ lockfile |
| uv run gat --help / validate | Chạy được; source có 0 skill, không lỗi |
| Full pytest suite | **38 passed** sau audit mở rộng |
| Fixture build codex/claude/gemini | Ba thư mục package và ba ZIP |
| Fixture distribution | Gemini root, hai plugin package và hai catalogs |
| SHA-256 và ZIP roundtrip | Nội dung khớp source |
| Dynamic discovery/rebuild | Tự nhận skill mới và bỏ file output cũ |
| Git fixture init/commit/tag/clone | Checkout tag giữ nguyên byte skill |
| Clean-source export + venv mới | uv sync locked/offline, help và validate thành công |
| Review độc lập | Hai lỗi URL/symlink được sửa bằng regression tests |
| Production path với source tạm | Identity production đúng, owner bắt buộc |
| Rebuild lỗi giữa chừng | Giữ nguyên mọi byte của output trước; dọn staging |
| Package bị sửa nội dung | Smoke phát hiện checksum mismatch, không báo pass |
| Audit CLI độc lập | 9 mục có kết quả đúng mong đợi, gồm cả exit codes thất bại có chủ đích |

Lệnh suite trên máy sandbox này:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp=artifacts/pytest-audit-expanded --tb=short
```

Các Git commits/tags trong tests chỉ thuộc repository fixture dưới artifacts/.
Repository source trên main chưa có commit, tag hoặc remote.

## Runtime evidence

| Runtime | Manifest acceptance | Install | Skill discovery | Invocation |
|---|---|---|---|---|
| Codex CLI 0.160.0 | passed qua plugin add | passed, enabled | passed qua app-server skills/list | blocked trong model smoke đọc file |
| Claude Code | not-run | blocked: không có executable trong PATH | not-run | not-run |
| Gemini CLI | not-run | blocked: không có executable trong PATH | not-run | not-run |

Codex kiểm tra bằng **CODEX_HOME riêng** dưới artifacts/codex-smoke-home. Không
ghi vào cấu hình Codex cá nhân hoặc đăng nhập. Các lệnh install/discovery thực tế:

```powershell
$env:CODEX_HOME = "$PWD\artifacts\codex-smoke-home"
codex plugin marketplace add "$PWD\artifacts\distribution" --json
codex plugin add game-agent-toolkit-fixture@game-agent-toolkit-fixture --json
codex plugin list --json
```

Plugin cài version 0.1.0. App-server schema được sinh từ CLI đang cài, rồi gọi
initialize → initialized → skills/list. Response chứa skill enabled:
`game-agent-toolkit-fixture:toolkit-probe`, pluginId đúng fixture.
Bằng chứng local: artifacts/codex-discovery.json; script probe dùng một lần cũng ở artifacts/.
Không có lỗi loader cho fixture. Loader đồng thời báo 11 skill Unity bên ngoài
workspace thiếu YAML frontmatter; đó là bộ cài sẵn khác, không được sửa trong task này.

`gat smoke` chỉ là preflight/version và static package checks. Kết quả cài/discovery
ở trên là thao tác kiểm chứng riêng, không được suy từ exit code của smoke.
Có mẫu docs/runtime-evidence.template.json để ghi kiểm tra thủ công tiếp theo.

## Audit bổ sung theo yêu cầu người dùng

38 tests pass, không skip, trong lần chạy có quyền Git cần thiết. Lần chạy sandbox
thường có 33/34 pass, lỗi ở Git clone/MSYS; chạy lại cùng assertion ngoài hạn chế đó
đã pass. Không sửa tests để bỏ qua clone hoặc giảm điều kiện nghiệm thu.

Đã thêm 4 tests: build/distribution production bằng project tạm; owner production
bắt buộc; rebuild lỗi giữ nguyên output trước; smoke phát hiện package bị sửa.
Source skills/ thực tế vẫn rỗng, không đưa skill test vào nguồn phát hành.

Audit black-box lưu tại artifacts/phase1-audit.json, script artifacts/audit_phase1.py.
Audit tự chạy CLI và so sánh bytes/hash giữa source, ZIP, ba package và distribution;
kiểm tra catalog paths và các exit code đúng khi source rỗng/metadata sai/thiếu option.
Exit code 2 của runtime preflight là kết quả dự kiến khi thiếu Claude/Gemini,
không được diễn giải là các runtime này đã pass.

Đã thử thêm một model smoke qua phiên CLI đang đăng nhập, với --ephemeral và
--sandbox read-only; không sao chép credentials và không đổi config cá nhân.
Prompt yêu cầu model đọc file skill đã đóng gói rồi trả marker, không cung cấp marker
trong prompt. Model đã gọi Get-Content nhưng sandbox con từ chối đọc file; câu trả
lời cuối báo không thể đọc. **Test này blocked, không pass**, dù CLI kết thúc exit 0.
Bằng chứng câu trả lời: artifacts/fixture-invocation.txt. Chưa có bằng chứng marker
GAT_FIXTURE_OK hoặc native plugin invocation qua model thành công.

Phiên CLI cũng báo unityMCP localhost không kết nối và 11 skill Unity cài sẵn thiếu
frontmatter; đó là cấu hình/bộ skill bên ngoài toolkit, chưa sửa trong audit này.
Home kiểm thử riêng chưa đăng nhập; không thực hiện login tự động.

## Giới hạn và chưa xác minh

- Chưa chạy GitHub Actions hoặc Ubuntu runner; workflow đã được cấu hình.
- Chưa có remote, dist tag hoặc cài từ GitHub/máy thứ hai.
- Model smoke đã thử nhưng blocked khi đọc file; chưa kiểm tra runtime Claude/Gemini.
- Chưa có skill chuyên môn hoặc evaluation chất lượng làm game.
- Parser kiểm tra cú pháp Markdown được mô tả trong skill-guidelines, không toàn bộ
  CommonMark/HTML. Không kiểm tra mạng hoặc anchor.
- Ownership marker không phải security boundary; không hỗ trợ concurrent build
  vào cùng output. Output lỗi/blocked không được coi là hoàn thành runtime checks.
- Manifest validation tĩnh là hợp đồng tối thiểu, không full upstream JSON schema.

## Môi trường và rủi ro đã xử lý

Sandbox Windows chặn DNS tải Python, tạo executable uv và MSYS named objects của Git;
setup và Git tests đã chạy bằng quyền cần thiết, không giảm assertion hoặc bỏ qua test.
Git autocrlf từng đổi byte sau clone; distribution hiện có .gitattributes `* -text`.
Source symlink/junction (kể cả ancestor) và link %23 có regression coverage.

Artifacts local bị ignore; không dùng package fixture để phát hành.
