# Quy trình phân phối Git

Repository source và distribution: [Maz2605/zanamaz-skill-pack](https://github.com/Maz2605/zanamaz-skill-pack).
Theo dõi [CI / Artifacts](https://github.com/Maz2605/zanamaz-skill-pack/actions)
và [Releases](https://github.com/Maz2605/zanamaz-skill-pack/releases).
Các ref distribution/dist-vVERSION dưới đây là quy ước cho bản phân phối được xuất bản.

CLI chỉ chuẩn bị artifacts; không tự tạo remote, push, tag hoặc release.
Chưa có license nguồn mở; cần chốt quyền chia sẻ trước khi phát hành công khai.

## Source và refs

- main: source được review.
- vVERSION: tag source đã kiểm tra.
- distribution: cây output được sinh, không sửa tay.
- dist-vVERSION: snapshot phân phối bất biến, tương ứng source tag/commit.

Không force-push hoặc di chuyển tag đã công bố. Nếu có lỗi, tạo version mới.
Không đưa fixture lên nhánh phân phối thật.

## Chuẩn bị bản thật

Trên source checkout sạch, đã có skill thật và owner marketplace thực tế:

```powershell
uv sync --locked
uv run gat validate
uv run pytest
uv run gat build --target all
uv run gat distribution --publisher "Maz2605"
```

Review báo cáo: fixture_mode=false, version đúng, source_commit không null,
source_dirty=false; kiểm tra nội dung và checksum, không chỉ tên file. Kiểm tra
runtime trên các môi trường có sẵn và công bố giới hạn của các môi trường còn thiếu.
Build không tải schema từ mạng và static checks không thay validator chính thức.

## Đưa output lên Git sau khi được phép

1. Commit/review source, tạo tag vVERSION trên commit đã kiểm tra; build lại từ
   checkout sạch để metadata trỏ đúng commit. Không dùng artifacts fixture của CI.
2. Dùng **checkout phân phối riêng**, không chuyển branch trong checkout phát triển.
   Lần đầu khởi tạo repository tạm tại bản sao của dist/distribution, branch distribution;
   các lần sau clone branch distribution từ remote vào thư mục riêng.
3. Đối chiếu file tree mới với bản cũ. Thay nội dung sinh ra, gồm cả dotfiles/catalogs;
   giữ nguyên .git của checkout. Review danh sách file cũ cần bỏ bằng `git status`;
   chỉ loại các file generated đã biết, không xóa đệ quy đường dẫn tính toán chưa kiểm tra.
4. Không copy .gat-managed.json lên Git. File này thuộc local build ownership;
   giữ .gitattributes, manifests, skills, catalogs, reports và README.
5. Review `git diff --stat`, `git diff --check`, package identities, checksums và refs.
   Commit tại checkout phân phối, gắn dist-vVERSION, push bình thường sau khi được phép.
6. Nếu remote đã thay đổi, fetch/review/rebuild trên cơ sở mới. Không force-push.
7. Cài từ dist tag trên máy khác và lưu bằng chứng. Đó mới là kiểm tra GitHub install
   thực tế; Git fixture test local không thay thế bước này.

`distribution-report.json` ghi source_commit, source_dirty, version, fixture_mode và
checksums skill. `.gitattributes` sinh `* -text` để Git không đổi bytes do autocrlf.

## CI và artifacts

validate.yml chạy Windows/Ubuntu: lockfile sync, tests, validate, build fixture và skill thật; upload artifacts.
distribution.yml là workflow_dispatch: validate/tests, sinh package/distribution
và upload artifact. Mặc định fixture mode; build thật cần source không rỗng và owner thật.
release.yml chạy khi push tag vVERSION: kiểm tra tag/version, validate/tests,
build packages/distribution và tạo GitHub Release với bốn ZIP. Chỉ workflow release
có contents: write để tạo release và push nhánh distribution/tag dist-vVERSION.
Sau khi upload release assets thành công, workflow ghi release-evidence.json gồm
source commit, URL release và CI run. Push refs là atomic và không force; release
tag đã công bố không được di chuyển. Không chạy hai release đồng thời.
Artifact không phải bằng chứng runtime đã được cài.

## Update/rollback

Mỗi release giữ cặp source/dist tags. Người dùng chọn dist tag mới hoặc quay lại tag
cũ, refresh/reinstall bằng runtime. Không tự động chuyển người dùng pinned tag sang
branch mới. Rollback không cần reset lịch sử source hoặc sửa tài nguyên game.
