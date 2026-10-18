# Brainstorm — ý tưởng đến thiết kế — Superpowers tùy chọn

## Chọn độ sâu khi Superpowers chủ trì

Áp dụng định nghĩa nhánh của dependency trước khi dùng hướng dẫn cân độ sâu của pack. Bounded chỉ khi flow đang thay đổi đã có trong source. Có một component, một popup hoặc UI framework không chứng minh đã có queue/inventory subsystem. Thêm subsystem/flow mới là architectural dù ít file; không hạ nhánh để dùng thiết kế ngắn trong chat. Nếu chưa biết flow tồn tại hay không, đọc source hoặc giữ lựa chọn architectural theo dependency, không đoán bounded. Đầu ra phải ghi classification và căn cứ khi dependency yêu cầu.

Nếu có superpowers:brainstorming, dùng nó làm workflow chủ trì và bổ sung câu hỏi/game design trong references. Tuân thủ các stage của workflow thực sự được chọn; không khởi động vòng thiết kế thứ hai. Không có dependency: dùng 5 bước nội bộ, thảo luận rồi chốt trước implement. Host Plan mode cấm ghi file thì trình bày spec trong chat dù hướng dẫn dependency đề nghị lưu/commit.

Kiểm tra inventory runtime, đọc skill dependency thực sự khả dụng rồi dùng tên namespace hiển thị. Không coi tên nhắc trong tài liệu là đã invoke. Không sao chép nội dung upstream hoặc tự cài dependency. Host mode/sandbox và phạm vi người dùng có hiệu lực cao hơn hướng dẫn lưu file hoặc chạy tool. Nếu workflow hiện tại đã hoàn tất một bước, mang quyết định/evidence sang bước tiếp theo thay vì lặp lại. Không gọi lại game-dev từ skill con.
