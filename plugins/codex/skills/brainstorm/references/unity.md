# Brainstorm — ý tưởng đến thiết kế — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Thiết kế theo project

Đọc UI framework đang dùng trước chọn uGUI/UI Toolkit hoặc custom stack. Phân biệt MonoBehaviour adapter, gameplay state và asset configuration; không ép mọi class thành ScriptableObject/service.

Xác định serialized data và prefab wiring sẽ chịu ảnh hưởng khi đổi interface. State runtime dùng chung qua asset phải có owner/reset rõ. Scene transition/pooling cần thiết kế cleanup và cancellation, không chỉ destroy path.

Editor tool cần xác định preview, validation, Undo và batch mutation phù hợp task. Đối chiếu giới hạn lưu field tại [Unity serialization](https://docs.unity3d.com/Manual/script-serialization.html) theo phiên bản project, không suy mọi dictionary đều được hỗ trợ.
