# Game Dev — tiếp nhận và chọn workflow — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Nhận diện và chọn knowledge

ProjectSettings/ProjectVersion.txt và Packages là nguồn mạnh; C# file đơn lẻ chưa chứng minh root Unity. Khi workspace nhiều project, xác định root đang được task nhắc hoặc hỏi rõ.

UI task cần lifecycle/serialized refs/input flow; save cần schema/migration và serializer thực tế; performance cần profiler evidence; editor tool cần runtime/editor boundary và asset mutation scope.

Không mặc định render pipeline, UI toolkit, async package hoặc loader. Có MCP chưa chứng minh đã nối đúng Editor/project; đọc state trước thao tác. Thiếu Editor không ngăn phân tích/sửa source đã được giao, nhưng phải ghi integration chưa kiểm.
