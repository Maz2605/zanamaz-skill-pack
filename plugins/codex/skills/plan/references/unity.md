# Plan — kế hoạch triển khai game — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Dependency Unity

Xác định asmdef/runtime-editor boundaries trước chia C# files. Thay serialized field có thể cần migration/attribute theo phiên bản; plan phải gồm ảnh hưởng prefab/scene, không đổi tên rồi coi xong.

Nếu thêm component, compile script trước wiring; giữ .meta/GUID khi di chuyển file. Editor tool plan gồm Undo/preview khi thay asset hàng loạt và xem diff serialized output.

Tách logic tests khỏi PlayMode interaction. Xác định Unity Test Framework version đã cài trước ghi lệnh; không thêm package chỉ để hoàn thành plan. Test runner cần project/editor path thật, chưa biết thì ghi cần xác định chứ không bịa command.
