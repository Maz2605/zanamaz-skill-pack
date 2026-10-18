# Test — thiết kế, viết và chạy kiểm tra — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Unity tests

Đọc com.unity.test-framework version và asmdef/test conventions. Chọn EditMode cho logic phù hợp, PlayMode cho scene/component lifecycle; cả hai không tự thay device checks.

Popup integration cần actual enable/disable và publisher lifetime; assert count trước/sau close. Serialized field/prefab wiring cần import/scene check, unit mock không bao phủ.

Chỉ chạy editor commands lấy từ project/toolchain thực tế, không giả executable path. Tham khảo [Unity Test Framework 1.1](https://docs.unity3d.com/Packages/com.unity.test-framework@1.1/manual/index.html) như versioned reference, không buộc project dùng 1.1.
