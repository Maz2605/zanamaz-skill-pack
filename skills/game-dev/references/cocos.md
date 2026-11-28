# Game Dev — tiếp nhận và chọn workflow — Cocos Creator TypeScript

## Context engine

Mục tiêu Cocos duy nhất: **Creator 3.8.8**, cho 2D/3D/mixed. Xác nhận từ metadata/config, packages và tsconfig thực tế; version khác báo ngoài phạm vi. Ghi dimension từng subsystem, camera/layers, physics backend, render pipeline và Web/native khi liên quan. Giữ .meta/UUID và serialized references; không sửa generated config để né lỗi. Manual URL /3.8/ là nhánh tài liệu, không cam kết hỗ trợ mọi patch.

## Nhận diện và chọn knowledge

Đọc Creator metadata/package/config và source decorator; phân biệt Creator TypeScript với web TS thuần hoặc Cocos2d-x. Không suy Creator 3.x chỉ vì có TypeScript.

UI task cần Node/Component lifecycle, event context và serialized properties; resources cần bundle/cache ownership; performance phân biệt Web/native. Chọn đúng reference theo version thực tế trước API details.

Không mặc định tool build/typecheck hoặc harness. Nếu hai engine cùng workspace, route theo project target rõ ràng; chưa rõ thì hỏi thay vì dùng cả hai API trong một lời giải.

## Phạm vi và đọc theo task

## Context handoff

2D: Sprite/UI/PhysicsSystem2D là evidence cho subsystem tương ứng. 3D: MeshRenderer, perspective camera hoặc physics 3D là evidence cần theo. Có cả hai thì ghi mixed; không suy dimension từ tên project hoặc một Canvas.

Đọc camera visibility/node layers riêng với physics groups/masks. Ghi pipeline từ settings/project config, không đoán custom pipeline. Web preview không thay Android/iOS native checks. Chỉ source thì camera wiring và actual backend chưa được xác minh runtime.

Handoff ngắn gồm project root, engine và patch, dimension/subsystem, camera/physics/pipeline liên quan, target, scope mutation, decisions, source evidence và not-run checks. Skill nhận chỉ mở thêm boundary còn thiếu; không gọi lại router hay quét lại toàn project.
