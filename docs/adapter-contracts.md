# Adapter contracts

Đối chiếu tài liệu chính thức ngày **2026-10-18**. Chưa xác nhận minimum runtime versions.

| Runtime | Manifest | Discovery |
|---|---|---|
| Codex | root plugin.json và .codex-plugin/plugin.json compatibility | root skills/ |
| Claude Code | .claude-plugin/plugin.json | root skills/ |
| Gemini CLI | gemini-extension.json | root skills/ |

Nguồn: [Codex package/marketplace](https://developers.openai.com/plugins/build/plugins),
[Claude manifest](https://code.claude.com/docs/en/plugins-reference),
[Claude marketplace](https://code.claude.com/docs/en/plugin-marketplaces),
[Gemini extension](https://geminicli.com/docs/extensions/reference/).

Một source skill → ba package nguyên byte → checksum → output. Tên production là
game-agent-toolkit; tên fixture là game-agent-toolkit-fixture. Manifest dùng name,
version, description; Codex thêm schema URL, author/repository/keywords và
extensions.com.openai.interface. Overlay compatibility giữ cùng identity, interface
và skills: ./skills/. Không có MCP, hooks hoặc credentials.

Source checkout cũng có hai manifest và .agents/plugins/marketplace.json trỏ ./.
Generated distribution giữ plugins/codex như trước. Tests đối chiếu metadata source,
package, ZIP và distribution để tránh lệch phiên bản.

Thư mục distribution có Gemini ở root; plugins/codex và plugins/claude; catalog
Codex .agents/plugins/marketplace.json; catalog Claude .claude-plugin/marketplace.json.
Các source.path đều tương đối root distribution. Claude owner phải được cung cấp
bằng --publisher; fixture dùng owner giả được gắn nhãn kiểm thử.

Kiểm tra tĩnh hiện chỉ kiểm tra hợp đồng manifest tối thiểu, identity/version,
catalog paths và checksum. Không tải JSON schema từ mạng và không thay thế validator
chính thức của runtime. Không được báo "runtime accepted" từ các kiểm tra này.

## Compatibility matrix

| Runtime | Quan sát local | Install / discovery / invocation |
|---|---|---|
| Codex CLI | 0.160.0 | Git fixture install/enabled và native model invocation đã pass |
| Claude Code | Không tìm thấy trong PATH lúc khảo sát | blocked |
| Gemini CLI | Không tìm thấy trong PATH lúc khảo sát | blocked |

Không suy từ model family sang runtime support. Mỗi lần cập nhật đặc tả cần review
manifest, chạy tests và ghi phiên bản runtime thực sự đã dùng.
