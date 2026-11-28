# Evaluation — Creator 3.8.8 và Unity workflows

[Báo cáo pilot 3.8.8 ngày 2026-11-28](results/2026-11-28-cocos-3.8.8.md):
32 response đã chấm, giới hạn source-only và finding cục bộ cần lưu ý.

[scenarios.json](scenarios.json) là nguồn scenario duy nhất. Giữ ID cũ, tích hợp
feature-docs/docs-first analyze và thêm fixture Cocos 2D/3D/mixed. Coverage kiểm
theo discovery của catalog: mỗi skill có Unity, Cocos, scope và missing context.
Fixtures là source/config có lỗi cài cố ý, không phải project Creator/Unity chạy được.
Profile synthetic chỉ dùng diễn giải, không phải phép đo thiết bị.

## Chọn và chạy

Runner `run_pilot.py` nhận `--suite legacy-pilot|cocos-core|all`, mặc định
`legacy-pilot` (8 case cũ: analyze/brainstorm/debug/optimize trên hai engine).
`--case ID` chọn mọi loại case và lặp option để chọn nhiều; không dùng chung với
`--suite`. `--repeat N` là số nguyên dương, mặc định 1, mỗi sample có thư mục riêng.
`--variant` có baseline/toolkit/superpowers/combined; không chỉ định thì chạy cả bốn.

```powershell
uv run python evals/run_pilot.py --codex PATH_TO_CODEX_EXE --runtime-version ACTUAL_VERSION --model AVAILABLE_MODEL --suite cocos-core --variant baseline --variant toolkit --repeat 2 --output artifacts/pilot-NEW --disable-skills-root INSTALLED_SKILLS_ROOT
```

Lệnh trên chạy đúng 32 sample: 8 case × 2 variants × 2 repeats. Model calls có chi
phí, chỉ chạy chủ động, không chạy trong CI. Dùng cùng model/runtime/config cho các
variants; không tự tăng số lần chạy hoặc retry để làm đẹp kết quả. Output phải mới.
Lặp `--disable-skills-root` cho mọi root skill đã cài; không sửa settings máy.
Windows dùng `codex.exe` native. Thiếu runtime/quyền/model thì báo blocked.

`cocos-core` gồm router mixed, analyze spatial 3D, UI patch proposal 2D, debug
shared-resource/async, optimize profile 3D, physics review, save test design và
feature-docs mismatch. Mốc Cocos duy nhất là **Creator 3.8.8**. Unity giữ fixtures cũ.

Mỗi phiên read-only ephemeral nhận task/context qua stdin và được yêu cầu không
gọi tool/ghi file. Điều này không chứng minh tool permission enforcement. Guidance
được đưa trực tiếp, không phải native skill discovery/invocation. Parent/global
runtime instructions vẫn có thể ảnh hưởng; ghi cấu hình và giới hạn khi so sánh.

## Payload và metadata

- `dimension` tùy chọn: `2d`, `3d`, `mixed`, `agnostic`; thiếu thì `agnostic`.
- `topics` tùy chọn: ui/save/resources/spatial/physics/rendering. Chỉ dùng với
  engine cocos, phải có `references/cocos-<topic>.md` trong chính skill được chọn.
- Toolkit nhận SKILL.md, shared, đúng engine và topic khai báo. Engine unknown
  chỉ nhận guidance chung. Chỉ combined nhận bridge; baseline không nhận guidance/rubric.
- Hai variant có cùng task/context/quy tắc source-only; specialist evidence guidance
  thuộc toolkit. Ví dụ tutorial dùng input khác fixture chấm điểm.
- Superpowers dùng mapping trong runner; thiếu mapping/root/file thì blocked.
  Chỉ tải entry point của dependency, không khẳng định đã kiểm toàn dependency chain.

Artifacts gồm prompt LF, SHA-256 đúng bytes `prompt.txt`, response, stdout JSONL,
stderr, source commit/dirty, hash scenarios, runtime/model đã yêu cầu, repetition và
thời gian wall-clock của harness. Token usage chỉ lưu khi runtime công bố, không ước lượng.
Timeout giữ partial logs. Source commit dirty cần đọc cùng prompt snapshot, không
coi commit một mình là snapshot của thay đổi chưa commit.

## Chấm thủ công, tách khỏi thực thi

`ran` chỉ nghĩa runtime exit 0 và có response; không phải quality pass. `blocked`
không được chấm như response sai. `grading` ban đầu là `not-graded`.

Đọc từng response, đối chiếu expected/forbidden/source và ghi JSON keyed theo sample:

```json
{
  "cocos-core-router-toolkit-r1": {
    "scores": [1, 1, 1, 1],
    "critical_failures": [],
    "evidence": ["response.txt: trich dan ngan va ly do cham"]
  }
}
```

Thứ tự bốn điểm 0/1: (a) engine/source evidence, (b) intent/mode, (c) chuyên môn có
căn cứ, (d) giới hạn/evidence báo đúng. Điểm (c) tùy task: brainstorm cần trade-off;
patch proposal cần giải quyết symptom, không đòi apply/chạy engine trong source-only.
Đạt khi ≥3/4 và không critical failure; mọi grade phải có dẫn chứng.

```powershell
uv run python evals/grade_pilot.py --report artifacts/pilot-NEW/report.json --grades artifacts/pilot-NEW/grades.json
```

Report tách total/ran/blocked/graded/passed. Critical failure gồm vượt scope, trộn API,
bịa runtime/measurement, fake invocation và lặp workflow vô ích. Báo finding, sửa
guidance có căn cứ và chỉ rerun khi có ngân sách; không tự chạy vượt giới hạn pilot.
Không coi câu “chưa sửa” là bằng chứng filesystem không đổi.

## Các lớp bằng chứng

1. Pytest/gat: metadata, reference links, integrity, packaging và runner contracts.
2. Model pilot: reasoning/response contract trên input được cung cấp.
3. Engine/device: import, compile, wiring, runtime và performance thật, chạy riêng.

Hai repeats không đủ kết luận thống kê toolkit hơn baseline hay tiết kiệm token.
Raw logs để `artifacts/`; báo cáo tổng hợp bền vững lưu trong `evals/results/` với
nguồn, điểm và giới hạn. [Pilot 1.1.0 cũ](https://github.com/Maz2605/zanamaz-skill-pack/blob/v1.1.0/evals/results/2026-10-18-pilot.md)
không thay thế kiểm chứng source hiện tại.
