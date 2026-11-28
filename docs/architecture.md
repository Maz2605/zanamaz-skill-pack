# Kiến trúc và CLI

## Ranh giới

`skills/` giữ nội dung thật; `templates/` giữ mẫu chưa kích hoạt; `tests/fixtures/`
giữ dữ liệu kiểm thử. Discovery chỉ đọc thư mục skill trực tiếp, bỏ file root như README.
Một thư mục con không có SKILL.md là lỗi, tránh âm thầm bỏ qua skill dở dang.

`src/game_agent_toolkit/` chia validator, builder, managed-output transaction,
CLI và runtime preflight. Adapter chỉ giữ manifest tối thiểu; không giữ skill riêng.
`evals/` chứa scenarios, source-only fixtures, runner explicit-payload và manual
grading, không phải engine runtime harness. Suite/topic metadata chọn payload;
discovery kiểm coverage. Các skill tự chứa references; builder không sinh knowledge.

## Giao diện

| Lệnh | Đầu vào | Đầu ra |
|---|---|---|
| `gat validate` | skills/ hoặc --skills-root | JSON status, errors, skill_count |
| `gat build --target all` | source + adapter templates | dist/packages, ZIP, build-report.json |
| `gat distribution --publisher NAME` | source + owner thật | dist/distribution và hai marketplace |
| `gat smoke --target all` | PATH; --package tùy chọn | JSON điều kiện runtime, 4 bước bằng chứng |

`--project PATH` là option toàn cục, đặt **trước** tên lệnh; mặc định current directory.
Các lệnh build/distribution cần checkout có pyproject.toml của toolkit.
`--target` nhận codex/claude/gemini/all; distribution luôn tạo đủ ba target.

`--fixture-mode` bắt buộc `--skills-root` và `--output`, không được ghi vào dist/.
Build thật chỉ đọc skills/ của project. Fixture có metadata `gat-fixture: "true"`
hoặc marker `.gat-fixture` không được dùng làm production source.

Exit 0: thao tác thành công; 1: validation/build thất bại; 2: tham số/điều kiện chạy
không hợp lệ. Smoke trả 0 nếu version preflight chạy được, dù các bước runtime vẫn
`not-run`; trả 2 nếu thiếu runtime/quyền và 1 nếu package kiểm tra tĩnh thất bại.

## Dữ liệu và an toàn output

Version duy nhất trong pyproject.toml. Báo cáo chứa source_commit (null nếu chưa
có HEAD), source_dirty, fixture_mode, skill_count, checksums SHA-256 theo đường dẫn.
Build report có thêm checksum ZIP. JSON báo lỗi không đồng nghĩa runtime đã chạy.

Validator cung cấp allowlist file; builder sao chép byte nguyên bản, so sánh hash
và kiểm tra ZIP. Timestamp ZIP cố định để build có nội dung tái tạo được trong cùng
môi trường và cùng metadata source.

Output trong checkout chỉ được đặt dưới dist/ hoặc artifacts/. Output bên ngoài
checkout phải là đường dẫn mới hoặc output đã thuộc công cụ. Không được chồng
source/project, đi qua symlink/junction hoặc nằm trong Git metadata.

Output đã tồn tại phải có `.gat-managed.json` đúng project, loại output và fixture
mode; thư mục không có marker hoặc có `.git` bị từ chối. Marker là quy ước ownership,
không phải cơ chế bảo mật chống người có quyền sửa filesystem.

Build staging cạnh output, kiểm tra xong mới rename; giữ backup để khôi phục khi
rename thất bại. Chưa hỗ trợ nhiều tiến trình build đồng thời vào cùng output.
Nếu cleanup backup bị OS chặn, công cụ báo lỗi thay vì giấu việc chưa dọn được.

Không cài, đăng nhập, sửa settings, commit hoặc truy cập mạng trong build/validate.
