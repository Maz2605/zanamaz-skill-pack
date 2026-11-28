# Hồ sơ feature — Unity C#

Xác định Unity version từ ProjectSettings/ProjectVersion.txt, packages từ manifest/lockfile và asmdef liên quan; chỉ ghi dependencies feature dùng thực tế. Không mặc định Addressables, DOTween, UniTask hoặc DI.

Ghi MonoBehaviour/service/ScriptableObject entry points; tách asset config khỏi runtime state. Với UI/pooling, ghi OnEnable/OnDisable/OnDestroy, owner của listener/coroutine/async và điều kiện bỏ completion cũ. Theo cả nơi đăng ký và cleanup.

Liệt kê scene/prefab, serialized fields và GUID/.meta có liên quan khi quan sát được. Source field không chứng minh prefab đã wire; thiếu Editor/MCP thì ghi wiring chưa xác minh, không bịa scene flow hoặc PlayMode pass. Save/schema đổi cần mô tả version/migration và consumer chịu tác động nếu thuộc feature.
