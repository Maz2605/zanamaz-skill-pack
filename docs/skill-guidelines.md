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
và chất lượng nội dung sẽ được đánh giá bằng scenarios ở phase sau.
