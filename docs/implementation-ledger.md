# Execution ledger — Phase 1

Ruling: workspace mới và user yêu cầu giữ nguyên vị trí; khởi tạo main tại chỗ,
không worktree/commit — không có lịch sử hoặc branch hiện hữu cần bảo vệ.
Ruling: chưa có spec file trước triển khai; yêu cầu user được ghi lại trong phase-1-design.md.
Ruling: dùng CLI Python package thay scripts/build.py wrappers — một giao diện gat thống nhất.
Pre-flight: validator cung cấp tập file allowlist cho builder; builder cung cấp packages
cho distribution; distribution phải kiểm tra mọi copy với checksum source.
Ruling: chưa có source commit thì ghi null; source dirty được đánh dấu, không giả commit.

RED: 3 API contract assertions failed before modules existed. Behavioral tests written before modules.
Environment: uv download required network escalation; uv executable setup required Windows sandbox escalation.
Ruling: runtime smoke is read-only preflight plus manual evidence runbook; never auto installs or calls a model.
Ruling: production distribution requires actual --publisher (Claude marketplace owner is required).
Ruling: Python/temp/cache kept local; pytest basetemp under ignored artifacts to avoid sandbox temp restrictions.

RED: Git checkout test exposed Windows autocrlf changing skill bytes after clone.
Fix: generated distribution .gitattributes uses * -text to preserve checksums through Git.
Git clone itself needs escalation in this sandbox because MSYS named objects are denied.

Review regression RED: encoded # in filenames was split as fragment after decoding;
build/distribution resolved a symlink root before validator could reject it (3 failed).
Fix: split URL before decoding only its path; preserve raw absolute root until validation.

Review follow-up RED: symlink ancestor was still accepted (2 failed); validator now
checks every ancestor before walking source. Full suite GREEN: 34 passed on Windows.
Final review: independent fresh-context reviewer found two P2 issues above; fixed
with reproducing tests. No production edits by reviewer. No remaining reported issues.
Task 1-7: complete within Phase1 scope, see docs/verification.md for evidence/limitations.
Clean-source export: uv sync --locked --offline, CLI help and empty validation passed
using a separate venv under artifacts/clean-source. No source project commits made.
Codex local fixture: marketplace add, plugin add/list, app-server skills/list succeeded
using CODEX_HOME under artifacts; invocation not attempted. Claude/Gemini unavailable.
Ruling: runtime install/discovery run manually in isolated home, outside read-only gat
smoke command. It does not change the CLI's non-mutating contract.

Follow-up audit requested by user: original 34 tests rerun and passed with required
Git sandbox escalation. Added 4 behavior tests for previously untested production,
publisher, failed-rebuild preservation, and tamper detection branches; 38 passed.
Independent CLI audit: 9 expected outcomes; hashes verified directly against source.
Codex discovery rechecked enabled fixture. Ephemeral authenticated model probe attempted
read-only Get-Content and was denied by the nested sandbox; invocation remains blocked,
not passed. Personal config/credentials unchanged; no source commit/push/publish.
