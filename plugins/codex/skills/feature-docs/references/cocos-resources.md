# Cocos 3.8.8 — hồ sơ hiện trạng resource và async ownership

Dùng khi đóng docs loader/preview/cache, nhất là docs cũ nói release theo consumer cuối. Mô tả source đang làm và quyết định cần giữ ở hai phần riêng; source vi phạm quyết định không biến vi phạm thành thiết kế được duyệt.

Hồ sơ giữ entry points load/open/close, asset identity, registry/cache nếu thực có, consumer và nơi acquire/release. Bổ sung timeline completion sau close/scene change và nhánh load failure. Không suy callback bị cancel nếu source chỉ disable node.

Ví dụ source close A gọi manual release trong khi docs nói registry giữ đến consumer cuối: ghi mismatch, dẫn cả close và load path; registry chưa tìm thấy thì ghi chưa xác minh. Đề xuất ref policy là next step, không mô tả như implementation đã tồn tại.

Kiểm đường dẫn, symbol, index và contract trực tiếp liên quan. Ghi source commit/ngày đối chiếu cùng giới hạn scene/runtime. Chưa có Editor thì không claim texture validity, memory hay bundle integration đã kiểm. User chỉ yêu cầu draft thì trả hồ sơ và dòng index trong chat, không nói đã lưu.

Nguồn đối chiếu 2026-11-28: [release management 3.8](https://docs.cocos.com/creator/3.8/manual/en/asset/release-manager.html); dùng để hiểu API, source project vẫn là bằng chứng mô tả hiện trạng.
