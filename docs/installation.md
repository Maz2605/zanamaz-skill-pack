# Cài đặt, sử dụng, cập nhật và rollback

Hiện toolkit chưa có remote, release hoặc skill thật. Các URL OWNER/REPO và tags
dưới đây là **mẫu để thay sau khi xuất bản**, không phải nguồn cài đang tồn tại.
Không cài fixture để làm game. Private repo cần quyền Git sẵn có; không nhúng token vào URL.

## Người phát triển

```powershell
git clone https://github.com/OWNER/REPO.git
cd REPO
git switch --detach v0.1.0
uv sync --locked
uv run gat validate
uv run pytest
```

Nếu muốn sửa và đóng góp, tạo branch phát triển riêng từ ref đã chọn.
Khi chưa có tag source, dùng checkout main để phát triển local.
Thay đổi version trong pyproject.toml rồi cập nhật lockfile bằng `uv lock`.
Build thật cần skill thật; ví dụ fixture có trong README.

## Người sử dụng — cài từ Git

Chỉ dùng khi source đã được build và xuất bản vào tag **dist-v0.1.0** theo runbook.
Không đăng ký nhánh main làm nguồn cài: main không chứa output build.

### Codex

```powershell
codex plugin marketplace add https://github.com/OWNER/REPO.git --ref dist-v0.1.0
codex plugin add game-agent-toolkit@game-agent-toolkit
codex plugin list
```

Hoặc mở Plugins trong Codex desktop, chọn nguồn `game-agent-toolkit` rồi cài plugin
cùng tên. Cú pháp plugin add đã đối chiếu CLI 0.160.0; dùng --help nếu phiên bản khác.
Không tự sửa config để bypass policy.
Khởi động chat mới và kiểm tra danh sách skill. Có thể cần refresh/restart client.

### Claude Code

Trong Claude Code, đăng ký marketplace từ ref đã chọn:

```text
/plugin marketplace add https://github.com/OWNER/REPO.git#dist-v0.1.0
/plugin install game-agent-toolkit@game-agent-toolkit
```

Git URL kèm #ref theo [tài liệu cài plugin](https://code.claude.com/docs/en/discover-plugins).
Nếu phiên bản không nhận ref URL, clone tag local theo luồng dưới; không tự chuyển sang main.
Dùng plugin list/details để xác nhận
component inventory, sau đó gọi skill theo namespace runtime hiển thị.

### Gemini CLI

```powershell
gemini extensions install https://github.com/OWNER/REPO.git --ref dist-v0.1.0
gemini extensions list
```

Giữ confirmation mặc định, không dùng --consent hoặc --auto-update trong quickstart.

### Phương án Git checkout local, ghim phiên bản rõ ràng

Đây cũng là đường dự phòng nếu một runtime không hỗ trợ cú pháp remote/ref mong muốn:

```powershell
git clone --branch dist-v0.1.0 https://github.com/OWNER/REPO.git toolkit-installed
codex plugin marketplace add ./toolkit-installed
claude plugin marketplace add ./toolkit-installed
claude plugin install game-agent-toolkit@game-agent-toolkit
gemini extensions install ./toolkit-installed
```

Codex desktop hoàn tất bước cài từ nguồn vừa đăng ký. Chỉ chạy dòng dành cho runtime
bạn sử dụng. Không cần uv/Python để dùng package đã sinh; cần Git và runtime tương ứng.

## Sử dụng trong game

1. Cài bộ skill vào runtime, xác nhận danh sách skill.
2. Mở Unity/Cocos/Playable project bằng agent đó.
3. Áp dụng rules template phù hợp bằng cách review và ghép vào rules hiện có.
4. Gửi task cụ thể; agent sử dụng skill phù hợp và báo checks thực sự đã chạy.

Không cần copy toolkit source vào game. Plugin chỉ cung cấp hướng dẫn và tài nguyên,
không tự cấp quyền filesystem, không tự cài game packages hoặc chạy editor.

## Update và rollback

- Source development branch: `git pull --ff-only`, sau đó `uv sync --locked`.
- Source pinned tag: `git fetch --tags`, chọn tag mới bằng `git switch --detach TAG`;
  không pull vào detached tag và không reset --hard để cập nhật.
- Package pinned tag: chọn dist tag mới, đăng ký/cài lại bằng quy trình runtime;
  một lệnh update không tự chuyển pin sang version mới.
- Checkout distribution local: kiểm tra không có sửa tay, fetch tags, switch tag mới;
  rồi refresh/reinstall plugin/extension. Runtime có thể giữ cache, không suy rằng
  đổi checkout đã cập nhật package đang dùng.
- Theo dõi branch distribution: dùng update/refresh của runtime khi muốn nhận bản mới.
- Rollback: cài lại từ dist tag cũ, xác nhận version và danh sách skill.
- Uninstall: dùng Plugins của Codex, `/plugin uninstall` của Claude hoặc
  `gemini extensions uninstall game-agent-toolkit`. Không xóa thư mục settings thủ công.

Sau update/rollback, chạy lại một task kiểm tra nhỏ. Không sửa các file trong
package được sinh; thay đổi nội dung phải quay về source main.
