# zanamaz-skill-pack

[GitHub](https://github.com/Maz2605/zanamaz-skill-pack) ·
[CI / Artifacts](https://github.com/Maz2605/zanamaz-skill-pack/actions) ·
[Releases](https://github.com/Maz2605/zanamaz-skill-pack/releases)

Base project cho thư viện skill dùng chung với **Codex, Claude Code và Gemini CLI**.
Một nguồn nội dung trong `skills/`, các package và catalog được sinh tự động.
Tên package Python/plugin hiện tại là `game-agent-toolkit`; CLI là `gat`.

**Source hiện tại gồm 10 skill chuyên môn** (bản phát hành 1.1.0 gồm 9). Ưu tiên Cocos
Creator 3.8.8 TypeScript cho 2D, 3D và mixed; Unity C# giữ hỗ trợ workflow hiện có:
[catalog](skills/README.md), [cách dùng](docs/usage.md).
Fixture chỉ kiểm tra đóng gói; không phát hành fixture như bộ skill làm game. Chưa chọn license nguồn mở.

## Bắt đầu phát triển

Cần Git và [uv](https://docs.astral.sh/uv/getting-started/installation/).

```powershell
git clone https://github.com/Maz2605/zanamaz-skill-pack.git
cd zanamaz-skill-pack
uv sync --locked
uv run gat --help
uv run gat validate
uv run pytest
```

`uv` chuẩn bị Python 3.12 nếu cần. Không cần Unity/Cocos Editor, model credentials
hoặc cài đủ ba agent để chạy validator, tests và build.
Build/validate không truy cập mạng; lần setup môi trường có thể cần mạng.

## Build các skill thật

Thêm thư mục skill theo [hợp đồng](docs/skill-guidelines.md), rồi:

```powershell
uv run gat validate
uv run gat build --target all
uv run gat distribution --publisher "Maz2605"
```

Không cần sửa danh sách skill trong script. Source rỗng validate được nhưng
build thật sẽ báo lỗi. `dist/packages` chứa ba package và ZIP;
`dist/distribution` là cây sẵn phân phối bằng Git. Chưa có lệnh tự push/publish.

## Dùng trong project game

Cài package vào runtime phù hợp, mở project game rồi yêu cầu agent thực hiện task.
Rules của game được áp dụng riêng từ templates; không copy toàn bộ toolkit vào game.
Chọn game-dev hoặc gọi trực tiếp theo catalog. Xem [release notes 1.1.0](docs/releases/1.1.0.md)
và giới hạn kiểm chứng; phiên bản phát hành không phải chứng nhận Editor/device hoặc tiết kiệm token.

Codex có thể dùng trực tiếp source checkout qua `.agents/plugins/marketplace.json`.
`plugin.json` chứa metadata portable; `.codex-plugin/plugin.json` cung cấp định dạng
tương thích như Superpowers. Các bản ZIP sinh ra chứa cả hai manifest.

**Superpowers là tùy chọn**, cung cấp quy trình planning/debugging/review và được
cài một lần cho runtime bạn dùng; toolkit không đóng gói kèm hoặc tự cài nó.
Không cần clone hai repo thủ công. Nếu đã có Superpowers, không cài thêm bản thứ hai.
Xem [cài đặt và Superpowers](docs/installation.md#superpowers-tùy-chọn).

- [Cài đặt, cập nhật và rollback](docs/installation.md)
- [Kiến trúc và CLI](docs/architecture.md)
- [Contracts và nguồn adapter](docs/adapter-contracts.md)
- [Quy trình phân phối Git](docs/release-process.md)
- [Permissions](docs/permissions.md)
- [Bằng chứng kiểm tra và giới hạn](docs/verification.md)
- [Template rules Unity/Cocos](templates/README.md)
- [Evaluation chuyên môn](evals/README.md)

Các file output không commit vào nhánh source. Không có API key hoặc cấu hình
agent nào cần được thêm vào repository. Fixture và lưu ý sandbox dành cho người
bảo trì nằm trong [hướng dẫn kiểm chứng](docs/verification.md).
