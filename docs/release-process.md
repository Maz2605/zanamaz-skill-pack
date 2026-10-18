# Quy trình phát hành

Repository: [Maz2605/zanamaz-skill-pack](https://github.com/Maz2605/zanamaz-skill-pack).
[CI / Artifacts](https://github.com/Maz2605/zanamaz-skill-pack/actions) ·
[Releases](https://github.com/Maz2605/zanamaz-skill-pack/releases).

## Source và refs

- main: source phát triển.
- vVERSION: tag source đã kiểm tra.
- distribution: output generated, không sửa tay.
- dist-vVERSION: snapshot cài đặt tương ứng source release.

Không force-push hoặc di chuyển tag đã công bố; lỗi nội dung cần version mới.
CLI chỉ chuẩn bị artifacts. GitHub workflow release thực hiện publish khi push tag.

## Chuẩn bị release

1. Cập nhật version trong pyproject.toml và uv.lock; đồng bộ root plugin.json và
   .codex-plugin/plugin.json từ metadata adapter. Thêm docs/releases/VERSION.md.
2. Chạy uv sync --locked, uv run gat validate và uv run pytest; review diff,
   quyền phân phối và giới hạn kiểm chứng. Chưa chọn license nguồn mở.
3. Commit và push main. Sau kiểm tra, tạo tag vVERSION trên commit sạch và push tag.
4. Xác nhận release assets, nhánh distribution, tag dist-vVERSION và
   release-evidence.json trỏ đúng source commit.

## CI và artifacts

validate.yml chạy Windows/Ubuntu: sync lockfile, validate, tests, build package và
distribution thật, rồi upload artifacts. Fixture packaging đã được kiểm trong tests.

release.yml chạy trên tag vVERSION: kiểm tag/version, validate/tests, build ba
package ZIP cùng distribution.zip và upload lên GitHub Release. Sau đó workflow
push distribution và dist-vVERSION bằng atomic push, không force. release-evidence.json
chứa source commit, URL release và CI run; .gat-managed.json không được commit.
Chỉ workflow release có contents: write. Không chạy hai release đồng thời.

Để kiểm tra output local, dùng uv run gat build --target all và
uv run gat distribution --publisher Maz2605. Output và báo cáo nằm trong dist/.
Artifact/static checks không chứng minh native installation hoặc Editor/device pass.

## Update và rollback

Ghim cặp source/dist tags. Cài tag dist mới hoặc quay lại tag cũ bằng runtime;
không sửa lịch sử source hoặc tự chuyển người dùng pinned tag sang branch mới.
Xem [hướng dẫn cài đặt](installation.md).
