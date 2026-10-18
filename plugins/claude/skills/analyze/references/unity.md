# Analyze — hiểu hệ thống đang có — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Bản đồ phân tích

Tìm bootstrap, scene entry, MonoBehaviour callbacks, persistent services và ScriptableObject consumers. Tách asset configuration khỏi mutable runtime state; đọc scene reload/pooling xem instance có được tái sử dụng.

Với listener, theo OnEnable/OnDisable và publisher lifetime. Với async/coroutine, đọc đường disable/destroy và completion cũ. Đừng mặc định thứ tự callback giữa hai object; field name không chứng minh object được wire trong prefab.

Chỉ có source thì ghi chưa kiểm tra overrides/PlayMode. Tra đúng version tại [Unity execution order](https://docs.unity3d.com/Manual/execution-order.html).
