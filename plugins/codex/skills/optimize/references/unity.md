# Optimize — hiệu năng dựa trên phép đo — Unity C#

## Context engine

Đọc ProjectSettings/ProjectVersion.txt, Packages/manifest.json và lockfile nếu có, asmdef cùng source tương tự. Ghi version/package thực tế; với API phụ thuộc version, đối chiếu tài liệu đúng phiên bản. Giữ .meta/GUID và serialized references. Không mặc định Addressables, DOTween, UniTask hoặc DI framework.

## Unity measurement

Dùng CPU/GPU modules, allocation call stacks, Memory Profiler hoặc Frame Debugger theo câu hỏi và công cụ đã có. Ghi Development/Release, deep profiling và overhead instrumentation; không so hai build config khác nhau như before/after.

UI redraw/layout, Update polling và Instantiate churn là nơi điều tra khi trace chỉ ra; không tự sửa hàng loạt LINQ/string trước đo. Resource unloading cần biết asset ownership/loader project.

[Unity Profiler](https://docs.unity3d.com/Manual/Profiler.html) là nguồn chọn công cụ; tra version/packages trước hướng dẫn cụ thể. Không có profiler/device thì chỉ đưa source risks và experiment plan.
