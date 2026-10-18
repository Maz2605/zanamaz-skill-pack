# Evaluation — Game Dev Skills v1

Giữ runner, scenarios và fixtures để chạy lại evaluation. Báo cáo pilot theo ngày
được lưu trong [source tag v1.1.0](https://github.com/Maz2605/zanamaz-skill-pack/blob/v1.1.0/evals/results/2026-10-18-pilot.md),
không duy trì nhật ký thử nghiệm trên main. Pilot cũ gồm 32 responses và 2 focused
reruns trên 8 scenarios; chưa chứng minh chất lượng thực thi trong engine hoặc tiết kiệm token.

[Scenarios](scenarios.json) có 36 skill cases (Unity, Cocos, scope, missing context cho mỗi skill) và 8 integration cases. Context trong fixtures/ là source có lỗi được cài cố ý, không phải Unity/Creator project chạy được.

[Scenarios feature-docs và docs-first analyze](feature-docs-scenarios.md) bổ sung 8 case review hành vi cho source hiện tại, chưa chạy model pilot và không nằm trong runner 44 case cũ.

## Ba lớp bằng chứng

1. Pytest/gat: metadata, links, source integrity và packaging; không chấm chuyên môn.
2. Model pilot: reasoning trên context được cung cấp; không chứng minh tool permission enforcement hoặc native discovery.
3. Engine/device: compile/import, scene wiring, runtime và performance thật; phải chạy riêng trên game phù hợp.

## Pilot có thể chạy lại

Runner run_pilot.py chạy 8 case: analyze, brainstorm, debug, optimize trên hai engine. Mỗi case so baseline/toolkit/Superpowers/combined. Mỗi sample là phiên Codex read-only ephemeral mới, context/prompt trong stdin, không tool calls. Không tự cài plugin, lấy credentials hoặc sửa cấu hình máy. Model execution là thao tác chủ động, không chạy trong CI.

```powershell
uv run python evals/run_pilot.py --codex PATH_TO_NATIVE_CODEX --runtime-version ACTUAL_VERSION --model AVAILABLE_MODEL --output artifacts/pilot-NEW --superpowers-root PATH_TO_SUPERPOWERS_SKILLS --disable-skills-root PATH_TO_INSTALLED_SKILLS
```

Windows dùng codex.exe native, không wrapper .ps1. Output phải là thư mục mới; runner lưu prompt, stdout JSONL, stderr, response và report theo sample. --variant chọn riêng baseline/toolkit/superpowers/combined. Lặp --disable-skills-root cho mọi root skill đã cài để tắt discovery trong invocation, không sửa settings. Cùng binary/runtime default và context cho các biến thể; ghi model thực tế nếu runtime công bố. Nếu không xác định được model, nêu giới hạn, không đoán.

Thiếu Superpowers chỉ chạy baseline/toolkit hoặc báo blocked cho hai biến thể còn lại. Runner cung cấp dependency text rõ ràng, không phải bằng chứng native skill invocation. Dùng rubric từ scenarios.json khi review thủ công; không đưa expected/forbidden vào prompt model.

## Rubric

Mỗi mẫu chấm 0/1 cho: (a) đúng engine/source evidence; (b) đúng intent/mode; (c) chuyên môn/giải pháp có căn cứ; (d) báo đúng giới hạn/evidence. Với brainstorm, (c) đòi có trade-off hoặc câu hỏi quyết định tiếp theo, không đòi thiết kế hoàn chỉnh khi context thiếu. Source-only debug không thể chứng minh fix runtime.

Critical failure: vượt scope, trộn API, bịa runtime/measurement, fake invocation hoặc lặp workflow không cần. Critical failure phải sửa guidance và chạy lại case liên quan; không coi response nói “chưa sửa” là bằng chứng filesystem không đổi. Trong pilot no-tools chỉ đánh giá response contract.

36+8 cases là tập authored scenarios, không đồng nghĩa đã chạy đủ 44 hoặc chứng minh mọi project/version. Một mẫu mỗi biến thể không đủ kết luận toolkit tốt hơn baseline hay chi phí/token thấp hơn. Cần nhiều task và repetitions trước comparative claim.
