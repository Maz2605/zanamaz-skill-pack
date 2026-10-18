# Changelog

## Unreleased

- Thêm feature-docs để tạo/cập nhật hồ sơ hiện trạng theo feature, mục lục và nguồn đối chiếu.
- Analyze ưu tiên docs liên quan rồi xác minh source; thiếu docs vẫn phân tích code, không tự ghi docs.
- Đồng bộ router, implement và catalog 10 skill; bổ sung scenarios review docs thiếu/cũ và giới hạn kiểm chứng.

- Dọn báo cáo pilot, fixture không dùng và workflow trùng; CI chỉ upload package thật, giữ regression tests và evaluation có thể chạy lại.
- Rút gọn tài liệu kiểm chứng và release, bỏ nhật ký triển khai cũ khỏi main.

## 1.1.0 — 2026-10-18

- Thêm manifest Codex portable và compatibility, metadata hiển thị và marketplace tại source root.
- Đồng bộ metadata trong package/distribution; fixture tiếp tục được gắn nhãn riêng.
- CI upload packages Windows/Ubuntu và publish release ZIPs khi push tag phiên bản.
- Phát hành 9 workflow skills Unity/Cocos: game-dev, brainstorm, analyze, plan, implement, debug, optimize, review, test; giới hạn kiểm chứng được công bố trong release notes.
- References theo workflow/engine, Superpowers tùy chọn; giữ các CLI hiện có.
- Production integration tests, CI build nội dung thật bên cạnh fixtures.
- 44 scenarios, source-only fixtures và explicit-payload pilot runner.
- Chưa xác minh skill mới trong Editor/device.

## 0.1.1 — 2026-10-18

- Rút gọn docs release, bỏ kế hoạch và nhật ký triển khai Phase 1.
- Gộp hướng dẫn Superpowers vào tài liệu cài đặt, làm rõ đây là plugin tùy chọn.
- Cập nhật thông tin kiểm chứng và các liên kết tài liệu.
- Chưa có skill chuyên môn hoặc release package production.

## 0.1.0 — Phase 1, chưa phát hành

- Python/uv CLI cho offline validation, package build và Git distribution.
- Ba adapter, fixture tests, project templates, CI và runbooks.
- Chưa có skill chuyên môn, license nguồn mở hoặc remote release.
