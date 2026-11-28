# Kiểm chứng và giới hạn

## Kiểm tra source

```powershell
uv sync --locked
uv run gat validate
uv run pytest
```

Tests bảo vệ validator, CLI, output safety, checksum/ZIP, manifest Codex và
package/distribution cho ba runtime. CI Windows/Ubuntu chạy suite rồi upload
package thật. Fixtures cần cho regression được giữ trong tests/fixtures;
không cài hoặc phát hành chúng như skill làm game.

Eval tests kiểm discovery coverage, chọn suite/case, repeat, engine/topic payload,
manual grading và hash prompt/partial logs; không tự gọi model. Pilot Creator
3.8.8 2D/3D/mixed chạy chủ động theo evals/README.md, cùng model/runtime giữa
variants; ran khác quality pass. Không dùng fixture/version cũ làm baseline cho
3.8.8. Báo cáo tổng hợp giữ nguồn, điểm và giới hạn; raw logs nằm trong artifacts/.

## Kiểm tra bản phát hành

Theo [quy trình release](release-process.md). Đối chiếu version, source_commit,
source_dirty=false, fixture_mode=false và checksums trong báo cáo build.
release-evidence.json trên distribution ghi URL release và CI run đã xuất bản.

Native install/discovery/invocation cần ghi runtime version, package/ref, command
và kết quả từng bước. gat smoke chỉ là preflight; exit 0 không chứng minh skill
đã được cài hoặc gọi. Engine/device checks phải có evidence từ môi trường thật.

## Giới hạn hiện tại

- [Evaluation](../evals/README.md) mới có source-fixture pilot, chưa chứng minh
  hiệu quả trên game thật, native invocation của toàn bộ skill hoặc tiết kiệm token.
- Validator hỗ trợ tập Markdown trong [hợp đồng skill](skill-guidelines.md),
  không toàn bộ CommonMark/HTML, URL mạng hoặc anchor.
- Static manifest checks không thay full upstream schema/runtime acceptance.
- Ownership marker là quy ước output; allowlist không phải secret scanner.
- Chưa hỗ trợ build đồng thời vào cùng output.

## Windows sandbox

Nếu cache/temp bị hạn chế, đặt UV_CACHE_DIR và UV_PYTHON_INSTALL_DIR vào
.cache/uv và .python trong checkout. Dùng --basetemp=artifacts/pytest-local
cho pytest; chỉ chọn thư mục dành riêng cho test vì pytest xóa basetemp cũ.
Lỗi quyền Git clone phải báo riêng, không skip test để che lỗi môi trường.
