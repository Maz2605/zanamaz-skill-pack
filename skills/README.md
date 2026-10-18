# Game Dev Skills — catalog v1

10 entry points hiện tại cho Unity C# và Cocos Creator TypeScript (1.1.0 phát hành 9; source bổ sung feature-docs). README này không đóng gói; gọi mỗi skill theo tên/namespace runtime hiển thị. Xem release notes để biết giới hạn kiểm chứng.

| Skill | Kết quả | Mutation |
|---|---|---|
| [game-dev](game-dev/SKILL.md) | Chọn và thực hiện workflow theo intent/engine | Theo scope gốc |
| [brainstorm](brainstorm/SKILL.md) | Ý tưởng đến thiết kế, gồm design | Không production |
| [analyze](analyze/SKILL.md) | Docs trước, source xác minh; flow và impact | Read-only |
| [feature-docs](feature-docs/SKILL.md) | Tạo/cập nhật hồ sơ và mục lục từng feature | Docs trong scope |
| [plan](plan/SKILL.md) | Task code/assets/data, contracts, checks | Tài liệu nếu host/scope cho phép |
| [implement](implement/SKILL.md) | Feature/refactor được giao | Theo scope |
| [debug](debug/SKILL.md) | Root cause hoặc fix + regression | Investigate / Fix |
| [optimize](optimize/SKILL.md) | Baseline, bottleneck, before/after | Analyze / Optimize |
| [review](review/SKILL.md) | Findings có vị trí và tác động | Read-only |
| [test](test/SKILL.md) | Cases, scripts hoặc run/report | Theo test mode |

Mỗi skill có reasoning chung, Unity, Cocos và Superpowers bridge. Chỉ đọc engine liên quan. Scope: gameplay/state, UI, save/data, async/event, resources, performance cơ bản và editor workflow. SDK ads/IAP, multiplayer, shader chuyên sâu, DOTS và Playable theo network chưa có hướng dẫn sâu.

Superpowers tùy chọn; không tự cài dependency hoặc bật Plan mode. Xem [cách dùng](../docs/usage.md), [rules](../templates/README.md), [evaluation](../evals/README.md).
