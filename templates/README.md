# Template rules cho project Unity và Cocos Creator

Một bộ skill dùng chung; mỗi game sở hữu rules mô tả cấu hình, kiến trúc và conventions thực tế của mình. Template chỉ là điểm khởi đầu, không tự kích hoạt hoặc cấp quyền cho agent.

## Cấu trúc trong game

```text
AGENTS.md
docs/agent/
  project-context.md
  architecture.md
  conventions.md
```

Không có file hoặc mục verification trong bộ template rules Unity/Cocos này. Project nhỏ có thể gộp nội dung vào AGENTS.md; khi gộp, thay các liên kết tài liệu bằng chỉ dẫn đến mục tương ứng.

## Cách áp dụng

1. Đọc rules hiện có, code, cấu hình và metadata của game trước khi điền template.
2. Dùng [AGENTS.md chung](common/AGENTS.md.template) làm file đầu mối; không ghi đè file đang có.
3. Điền [context](common/project-context.md.template), [kiến trúc](common/architecture.md.template) và [conventions](common/conventions.md.template) bằng thông tin thực tế.
4. Ghép phần bổ sung [Unity C#](unity/AGENTS.md.template) hoặc [Cocos Creator TypeScript](cocos/AGENTS.md.template). Chỉ đưa rules thiết yếu vào AGENTS.md; chuyển chi tiết vào tài liệu tương ứng, không để hai nguồn nội dung lặp nhau.
5. Thay mọi REPLACE bằng thông tin có căn cứ hoặc ghi rõ chưa xác định/không áp dụng. Phân biệt thông tin đọc từ project với quyết định do người phụ trách xác nhận.
6. Đưa bản rules đã điền cho người phụ trách review. Mâu thuẫn cần được nêu rõ; không tự áp đặt framework hoặc kiến trúc mới để khớp template.

Agent có thể chuẩn bị bản rules ban đầu khi được yêu cầu; không tự thêm quy tắc bền vững từ ghi chú tạm thời. Template cập nhật không tự ghi đè rules của game.

## Nhiều runtime

AGENTS.md và docs/agent là nguồn nội dung chuẩn. Các mẫu [CLAUDE.md](common/CLAUDE.md.template) và [GEMINI.md](common/GEMINI.md.template) là file đầu mối bổ sung nếu cần, dùng cơ chế context của runtime đang cài. Không duy trì ba bản rules độc lập hoặc giả định mọi runtime tự đọc cùng một file.

Các template skill và Playable hiện có nằm ngoài phạm vi bộ rules Unity/Cocos này.
