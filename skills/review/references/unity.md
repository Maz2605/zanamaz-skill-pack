# Review — findings có tác động — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Review Unity

Đọc serialized field changes, prefab/scene impact, .meta/GUID và asmdef dependencies. Đừng đề xuất đổi tên field như style-only nếu có dữ liệu đã serialize.

Xem subscriptions/static services qua scene reload và pooled reuse; cleanup phải theo lifetime thật. Async/coroutine/tween semantics theo package. Editor code không được leak vào runtime assemblies.

Với ScriptableObject mutable state, xem ai ghi và khi nào reset; không mặc định nó sai nếu project thiết kế ownership rõ. [Serialization reference](https://docs.unity3d.com/Manual/script-serialization.html) hỗ trợ kiểm compatibility đúng version.
