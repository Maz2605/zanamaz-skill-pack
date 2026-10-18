# Review — findings có tác động — reasoning chung

## Mức độ và bằng chứng

Critical: mất dữ liệu/crash phổ biến hoặc sai chức năng cốt lõi có đường kích hoạt rõ. Important: regression thực tế hoặc contract violation trong đường sử dụng hợp lệ. Minor: cải thiện có tác động hạn chế; tách style khỏi blocking findings.

Finding tốt: “Enable đăng ký listener, close không gỡ. Reopen hai lần khiến publisher còn hai registrations, có thể commit reward hai lần. Cần cleanup theo owner lifetime và regression reopen.” Dẫn source của cả registration/consumer nếu ảnh hưởng reward là điều được khẳng định.

## Checklist theo thay đổi

- State: có transition không hợp lệ, reward double-commit, reset thiếu khi retry?
- UI: back/close giữa animation/load, input lock, exclusive popup ownership?
- Data: field rename/schema version, defaults, corrupt/future save, write failure?
- Async/resource: old completion, callback identity, release còn consumer?
- Editor tool: selection scope, partial mutation, Undo/recovery và generated assets?

Nếu chỉ static evidence, mô tả perf risk thay vì số đo. Không có đủ context thì hỏi hoặc ghi assumption có thể đổi conclusion.
