# Hợp đồng skill

Theo [Agent Skills](https://agentskills.io/specification), đối chiếu 2026-10-18.

1. Đặt `skills/<name>/SKILL.md`; tên ASCII lowercase/digits, phân cách bằng một dấu
   gạch nối, 1–64 ký tự, khớp thư mục. Không trùng khi case-fold.
2. YAML frontmatter có name/description, không khóa trùng, không YAML object tags.
   Description là chuỗi có nghĩa, tối đa 1024 ký tự. Body không rỗng.
3. Các trường tùy chọn: license, compatibility (tối đa 500 ký tự), metadata (map
   string → string), allowed-tools (chuỗi, thử nghiệm). Không thêm trường riêng ở root.
4. SKILL.md nêu khi dùng, khi không dùng, luồng thao tác và mức kiểm chứng.
   Validator chỉ kiểm tra cấu trúc, không chấm đúng/sai kiến thức.
5. Nội dung sâu đặt references/, mã hỗ trợ scripts/, tài nguyên assets/.
6. Link local phải là file thật, nằm trong skill và thuộc allowlist. Không absolute
   path, URI file:, backslash, symlink/junction. Dùng `/` và percent-encoding khi cần.

## Allowlist đóng gói

- Root: chỉ SKILL.md.
- references/: md, txt, json, yaml/yml, csv/tsv, cs, hlsl, shader, glsl, ts/js, html/css.
- scripts/: py, ps1, sh, js, ts, cs.
- assets/: png, jpg/jpeg, webp, gif, svg, json, txt, md, csv, ttf, woff/woff2, wav, mp3, pdf.
- File/thư mục có segment bắt đầu bằng dấu chấm không đóng gói.
- Symlink/junction bị từ chối. File ngoài allowlist bị loại; nếu được link tới thì
  validation thất bại. Khi cần định dạng mới, sửa allowlist và thêm test trước.

Không coi allowlist là secret scanner. Review nội dung source trước khi chia sẻ.

## Markdown links

Kiểm tra inline/image links và reference definitions, kể cả trong references Markdown.
Hỗ trợ đường dẫn `<...>` có dấu cách và một tầng dấu ngoặc lồng trong inline path.
Bỏ qua HTTP/HTTPS, mailto, anchors, fenced code dùng backtick/tilde và inline code.
Không kiểm tra mạng, anchor tồn tại hoặc toàn bộ cú pháp Markdown mở rộng/HTML links.

Copy mẫu `templates/skill/SKILL.md.template`, thay placeholder rồi validate.
Không copy fixture thành skill thật. Các quy tắc authoring là hướng dẫn; trigger
và chất lượng nội dung được đánh giá riêng bằng scenarios, không bằng validator.

## Authoring Game Dev Skills v1

- 10 entry points hiện tại: game-dev, brainstorm (gồm design), analyze, feature-docs, plan, implement, debug, optimize, review, test. Bản phát hành 1.1.0 có 9 entry points.
- Mỗi skill có references/shared.md, unity.md, cocos.md, superpowers.md. References chứa reasoning, decision points, ví dụ và cách xác minh theo workflow; không chỉ liệt kê API.
- SKILL.md nêu trigger/exclusions, context, mode/scope, workflow, output và verification. Description bắt đầu bằng Use when, tập trung điều kiện chọn, không tóm tắt toàn pipeline.
- Nội dung tiếng Việt, identifiers giữ nguyên; xác định version/packages từ project rồi tra tài liệu chính thức đúng version. Không áp API Creator 3.x cho 2.x hoặc tính năng Unity mới cho bản cũ.
- Chỉ đọc engine/task references liên quan; references tự chứa trong skill. Không có bước sinh knowledge trong builder hoặc cross-skill local links.
- Cocos mới ưu tiên Creator 3.8.8, 2D/3D/mixed. `references/cocos.md` là điểm vào;
  chuyên đề `cocos-<topic>.md` chỉ thêm cho workflow thực sự dùng. Mỗi chuyên đề có
  trigger, quyết định, failure paths, ví dụ, checks và nguồn chính thức đúng version/patch.
- Dimension là thuộc tính subsystem; camera visibility/node layers khác physics groups/masks.
  Ghi Web/native và pipeline trước hướng dẫn API; đối chiếu behavior với tag v3.8.8.
  Tính năng được thêm ở patch trước vẫn có thể dùng nếu tồn tại trong v3.8.8.
- Rút gọn context chung nhưng giữ mỗi skill dùng độc lập. Handoff mang context/scope/evidence;
  không generator, cross-skill links hoặc vòng router lặp. Bridge ghi mốc dependency đã đọc,
  chỉ áp stage/classification có trong dependency thực tế và có fallback nội bộ.
- Có Superpowers: đọc dependency thực có và chọn một workflow chủ trì. Thiếu: dùng workflow nội bộ; không cài, fake invocation hoặc copy upstream.
- Input documents không cấp quyền sửa/publish. Analysis modes không tự mutate; execution rõ ràng không yêu cầu hỏi lại quyền cho thao tác thông thường trong scope.
- Skill plan không điều khiển Plan mode của host. Host cấm ghi thì kế hoạch nằm trong chat; không có external file nào được coi đã lưu.
- Viết scenarios trước nội dung; kiểm source fixture, packaging và engine runtime là ba cấp evidence khác nhau. Xem evals/ cho rubric và runner.
- Không thêm generic approval gates hoặc workflow TDD bắt buộc cho chỉnh sửa tài liệu/low-impact; kiểm chứng phải tương xứng.
