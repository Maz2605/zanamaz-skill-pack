# Implement — triển khai đúng project — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Triển khai C#

Đọc cách project dùng MonoBehaviour lifecycle, serialized fields và asmdef. Giữ runtime/editor boundaries; đừng đưa UnityEditor vào runtime assembly. Đổi field cần xem dữ liệu cũ và prefab overrides; không mặc định hot reload sẽ giữ state đúng.

Subscription, coroutine/tween/async cần lifetime tương ứng enable/disable hoặc lifetime toàn instance theo contract. Pooled object cần reset state khi reuse; không rely chỉ OnDestroy.

Giữ .meta/GUID khi move/rename; không chỉnh serialized YAML khi chưa hiểu format/wiring. Không có Editor: sửa source, kiểm tra diff và ghi import/compilation/PlayMode chưa chạy. [Serialization reference](https://docs.unity3d.com/Manual/script-serialization.html) phải được chọn theo version.
