# Phase 1 — thiết kế đã duyệt

Ngày: 2026-10-18. Sản phẩm: Game Agent Toolkit. Workspace: F:/Tools/MazAgentSkill.

## Mục tiêu

Một nguồn skills, ba adapter Codex/Claude/Gemini; Python 3.12 + uv; CLI gat;
validator offline; build package và cây Git distribution; fixture, tests, CI và tài liệu tiếng Việt.
Chưa viết skill game thật, chưa chọn license, chưa commit/push/publish hoặc tạo remote.

## Luồng và hợp đồng

Source main → discovery → validation → package ba runtime → distribution tree.
Source version duy nhất trong pyproject.toml. Tag source vVERSION, tag phân phối dist-vVERSION.
Distribution có Gemini ở root, plugins/codex, plugins/claude và hai marketplace catalogs.
Output dùng staging, marker ownership, checksum; fixture mode được gắn nhãn rõ và tách output.
Source rỗng validate được, build thật thất bại. Templates không phải skills phát hành.

## Nghiệm thu

Tests metadata/link/path safety, build lặp, checksum, dynamic discovery, catalogs và Git checkout.
CI Windows/Ubuntu không cần credentials hoặc editor. Runtime report phân biệt manifest,
package, discovery, invocation; không có bằng chứng thì blocked/not-run.
Clone/build local và cài nguồn Git đều có runbook. Không có installer tự động.
