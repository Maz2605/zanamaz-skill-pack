# Game Dev — tiếp nhận và chọn workflow — Cocos Creator TypeScript

## Context engine

Xác định Cocos Creator version từ metadata/config thực tế, package/lockfile, tsconfig và component tương tự; không suy version từ tên thư mục. Template này dành cho TypeScript, không Cocos2d-x. Giữ .meta/UUID, scene/prefab references và generated configuration. API 3.x không tự áp dụng cho 2.x.

## Nhận diện và chọn knowledge

Đọc Creator metadata/package/config và source decorator; phân biệt Creator TypeScript với web TS thuần hoặc Cocos2d-x. Không suy Creator 3.x chỉ vì có TypeScript.

UI task cần Node/Component lifecycle, event context và serialized properties; resources cần bundle/cache ownership; performance phân biệt Web/native. Chọn đúng reference theo version thực tế trước API details.

Không mặc định tool build/typecheck hoặc harness. Nếu hai engine cùng workspace, route theo project target rõ ràng; chưa rõ thì hỏi thay vì dùng cả hai API trong một lời giải.
