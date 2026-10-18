# Debug — điều tra và sửa nguyên nhân — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Điều tra Unity

Xem static event/persistent publisher có giữ subscriber qua scene/reload không; đọc enter-play-mode settings trước suy reset static state. Pooling khiến disable và destroy khác lifetime.

Coroutine, Task hoặc tween có semantics riêng: tra code/package thực tế, đừng giả chúng cùng bị dừng khi disable. Với missing reference, đọc prefab overrides, scene wiring và .meta/GUID trước thêm fallback Find.

Tách C# exception, serialization/import error và runtime timing. Chỉ sửa source khi không có Editor thì báo chưa tái hiện PlayMode. [Execution order](https://docs.unity3d.com/Manual/execution-order.html) dùng để kiểm tra callback assumptions theo version.
