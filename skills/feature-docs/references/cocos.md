# Hồ sơ feature — Cocos Creator TypeScript

Xác định Creator version từ metadata/config, packages/lockfile và tsconfig thực tế. Không suy 2.x/3.x từ tên thư mục, không áp API Unity hoặc Cocos2d-x.

Ghi ccclass/components, scene/prefab entry points, serialized properties và .meta/UUID liên quan khi có evidence. Theo event target, callback/context identity, scheduler/tween owner và async completion khi Node disable/destroy. Disabled không đồng nghĩa destroyed.

Với assets/bundles, mô tả load/cache/consumer/release ownership và dependencies trực tiếp. Nếu chỉ đọc TypeScript, ghi rõ chưa kiểm hierarchy, overrides, Creator import/runtime; không suy typecheck pass thành scene wiring đúng.
