<div align="center">

# Project Logbook

**Đóng cuộc trò chuyện, vẫn tiếp tục được dự án.**

Project Logbook là tiện ích dành cho Claude Code và Codex. Khi bạn mở cuộc trò chuyện mới để viết tiếp báo cáo, làm khảo sát hay hoàn thành luận văn, AI có thể đọc lại các quyết định và kế hoạch trong thư mục dự án, tìm những phiên còn dang dở và kiểm tra các tệp bạn đã tự sửa.

[Bắt đầu](#bắt-đầu) · [Xem ví dụ](examples) · [English](README.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![Giấy phép MIT](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

| Bạn nhập lệnh | AI sẽ làm gì? |
|---|---|
| `project-logbook setup` | Xem thư mục, hỏi tối đa hai lượt rồi đề xuất cách tổ chức dự án. Chỉ ghi tệp khi bạn đồng ý. |
| `project-logbook check` | Rà soát những chỗ thiếu hoặc mâu thuẫn trong hồ sơ dự án và hỏi ý kiến bạn trước khi sửa. |

## Bạn đã sửa báo cáo giữa hai phiên

Phiên trước bị ngắt khi AI đang viết dở mục 2. Bạn mở bản thảo trong Word và sửa mục 1. Khi bạn nhờ AI viết nốt mục 2 trong một cuộc trò chuyện mới, phần bạn vừa sửa sẽ ra sao?

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/story-vi-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/story-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-vi-wide-dark.svg">
  <img src="docs/images/story-vi-wide-light.svg" alt="Phiên bị ngắt, bạn sửa trong Word, phiên sau xác nhận rồi giữ phần bạn sửa ở bản 3.">
</picture>
</p>

Trong [ví dụ khảo sát tại thư viện](examples), AI giữ lại câu bạn bổ sung về nguồn tài trợ và lưu ý rằng chưa có tài liệu xác nhận thông tin này. Bạn có thể [so sánh ba bản thảo](examples#compare-the-drafts) và đọc toàn bộ cuộc trao đổi bằng tiếng Anh.

## Bắt đầu

Hãy chọn ứng dụng AI có thể đọc và sửa **cùng một thư mục dự án** qua nhiều phiên. Lần đầu, bạn nên thử với một dự án giả định.

**Claude Code** — Gửi yêu cầu dưới đây rồi xem kỹ các quyền mà ứng dụng đề nghị cấp.

```text
Cài project-logbook cho mọi dự án của tôi từ
https://github.com/trongtrd/project-logbook
```

**Codex hoặc cả hai công cụ** — Nếu máy đã có [Node.js](https://nodejs.org) phiên bản 22.20 trở lên, hãy mở Command Prompt trên Windows hoặc Terminal trên macOS rồi chạy lệnh sau.

```bash
npx skills add trongtrd/project-logbook -g
```

**Muốn cài mà không cần dùng dòng lệnh?** Tải [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip) từ bản phát hành mới nhất. Giải nén và đặt thư mục chứa `SKILL.md` vào vị trí tương ứng bên dưới. Bản đã phát hành có thể khác với mã nguồn ở nhánh này.

<details>
<summary>Vị trí cài đặt và mức độ kiểm thử trên từng ứng dụng</summary>

Tạo các thư mục còn thiếu. Ký hiệu `~` chỉ thư mục người dùng. Trên Windows, nhập `%USERPROFILE%` vào thanh địa chỉ của File Explorer. Trên Mac, mở Finder, nhấn Command + Shift + G rồi dán đường dẫn.

| Ứng dụng | Vị trí hoặc thao tác | Đã kiểm thử đến đâu? |
|---|---|---|
| Claude Code, thẻ Code của Claude Desktop | `~/.claude/skills/` | Đã thử bản dòng lệnh trên Windows với phiên bản 1.1 |
| Codex, ChatGPT Desktop có Codex | `~/.agents/skills/` | Đã thử bản dòng lệnh với 1.1. Trong ChatGPT mới thử đọc hồ sơ theo hướng dẫn |
| [Google Antigravity](https://antigravity.google/docs/customization-discovery/) | `~/.agents/skills/` hoặc `~/.gemini/config/skills/` | Mới đối chiếu tài liệu hướng dẫn |
| Cowork, claude.ai | [Tải tệp ZIP lên](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Chưa thử. Cần kiểm tra khả năng truy cập lại thư mục qua các phiên |

</details>

**Kiểm tra sau khi cài.** Khởi động lại ứng dụng. Mở thư mục gốc của dự án trong một cuộc trò chuyện mới và hỏi “Project-logbook có những lệnh nào? Hãy đọc hướng dẫn, cho tôi biết phiên bản và giữ nguyên mọi tệp.” Câu trả lời cần có `setup` và `check`. Nếu ứng dụng không tìm thấy tiện ích, hãy kiểm tra đường dẫn `skills/project-logbook/SKILL.md` xem có bị lồng thêm một thư mục khi giải nén không. Nếu PowerShell chặn `npx`, hãy dùng Command Prompt.

**Thiết lập dự án.** Nhập `project-logbook setup`. Trước khi đồng ý, hãy xem lại ngôn ngữ, cách bố trí thư mục, cách bảo quản tài liệu gốc và những việc AI được phép làm. Nếu AI ghi tệp khi chưa được phép, hãy dừng lại và kiểm tra những gì đã thay đổi.

**Thử mở cuộc trò chuyện mới.** Mở lại thư mục dự án và hỏi “Dự án này nhằm mục đích gì, việc gì tuyệt đối không được làm, bước tiếp theo là gì và bạn dựa vào những tệp nào để trả lời?” Đối chiếu câu trả lời với kế hoạch đã thống nhất.

## Khi nào nên dùng?

Tiện ích phù hợp khi dự án kéo dài qua nhiều phiên, bạn thường đổi ứng dụng hoặc tự sửa tài liệu. Với công việc ngắn hoặc nhóm đã theo dõi tiến độ hiệu quả, một tệp ghi chú có thể là đủ.

- Khi bạn nói “Làm tiếp nhé”, AI sẽ đề xuất bước tiếp theo và chờ bạn trả lời.
- Khi bạn giao việc cụ thể, AI có thể làm trong phạm vi được phép. Nếu có phiên còn mở hoặc các bản sao mâu thuẫn liên quan đến công việc đó, AI cần làm rõ trước khi sửa.
- Khi muốn dừng, hãy nói “Đóng phiên”. AI cũng cần hoàn tất nhật ký khi làm xong việc bạn giao.

## Thư mục dự án lưu những gì?

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/session-vi-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/session-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-vi-wide-dark.svg">
  <img src="docs/images/session-vi-wide-light.svg" alt="Kiểm tra thư mục, mở nhật ký trước khi sửa, đóng nhật ký và cập nhật bước tiếp theo.">
</picture>
</p>

| Tệp | Nội dung |
|---|---|
| `AGENTS.md` | Mục tiêu, ngôn ngữ, thư mục, giới hạn và thứ tự đọc hồ sơ |
| `CLAUDE.md` | Một dòng dẫn Claude đến `AGENTS.md` |
| `00_admin/STATUS.md` | Sản phẩm hiện tại, bước tiếp theo và vấn đề cần làm rõ |
| `00_admin/DECISIONS.md` | Các quyết định còn hiệu lực của bạn và lý do |
| `00_admin/sessions/` | Một nhật ký ngắn cho mỗi phiên có thay đổi tệp |
| `00_admin/check.py` | Chương trình chỉ đọc để kiểm tra hồ sơ, thời điểm lưu tệp và các bản sao có thể phát sinh khi đồng bộ |

Chỉ `00_admin` là cố định. Một cuộc khảo sát có thể cần thư mục riêng cho thiết kế, dữ liệu gốc, phân tích và báo cáo. Một khóa học có thể cần thư mục cho học liệu, học viên và hậu cần. Các thư mục này được tạo khi có tệp đầu tiên.

Hồ sơ được lưu dưới dạng văn bản thuần túy. Bạn không cần thêm tài khoản, máy chủ, chương trình chạy ngầm hay Git. Ứng dụng AI có thể gửi nội dung đã đọc tới nhà cung cấp. Hãy kiểm tra quy định về dữ liệu trước khi mở tài liệu mật.

## Rà soát dự án đang thực hiện

Nhập `project-logbook check` kể cả khi bạn chưa từng dùng tiện ích này. AI đối chiếu quy tắc, tiến độ, quyết định và công việc gần đây để tìm những điểm chưa thống nhất về thời hạn, việc đã xong nhưng vẫn nằm trong kế hoạch và những quyết định bạn chưa từng đưa ra. Hãy xem kỹ đề xuất trước khi cho phép sửa.

Chương trình Python chỉ kiểm tra các chi tiết kỹ thuật và cần Python 3.8 trở lên. Nếu máy không có Python, AI có thể kiểm tra thủ công một phần. Nếu kết quả thiếu dòng `Checked:`, chưa có căn cứ xác nhận chương trình đã chạy xong.

## Kết quả thử nghiệm và giới hạn

Trong một đợt thử nghiệm trước đây trên Windows, cả nhật ký dự án và tệp ghi chú thông thường đều giúp AI nêu đúng bước tiếp theo trong cả tám lần thử. Khi có nhật ký, cả tám lần AI đều chờ người dùng trả lời. Khi chỉ có tệp ghi chú, không lần nào AI chờ. Nhật ký có quy tắc yêu cầu chờ, còn tệp ghi chú thì không. Vì thử nghiệm so sánh toàn bộ hai cách làm nên chưa thể xác định riêng tác dụng của cách tổ chức tệp.

[Kết quả và các lần thử chưa thành công](tests/RESULTS.md) · [Cách thử lại](tests/trials/README.md)

- Các thử nghiệm đã công bố cho phiên bản 1.1 dùng dự án giả định và công cụ dòng lệnh. Chưa thể kết luận về hiệu quả của phiên bản 1.2, toàn bộ quá trình cài trên ứng dụng máy tính, độ tin cậy lâu dài, dự án phần mềm hay đồng bộ giữa hai máy.
- Quy tắc chỉ hướng dẫn AI, không thể khóa tệp hay buộc AI xin phép. Mỗi tài liệu chỉ nên có một người hoặc một phiên chỉnh sửa tại một thời điểm.
- Thời điểm lưu không phản ánh đầy đủ việc xóa, đổi tên hoặc thay đổi tệp mà vẫn giữ ngày cũ hay trùng thời điểm. Git và phần mềm đồng bộ có thể khiến chương trình báo nhầm. Phiên bản 1.2 lưu ý cả những tệp được lưu trong vòng một phút sau nhật ký. Dùng `--all` để xem đủ đường dẫn.
- Chương trình đọc mẫu văn bản từ tối đa mười tài liệu và ba nhật ký gần nhất. Một số thư mục được bỏ qua, gồm thư mục ẩn, thư mục được chỉ định loại trừ và một số thư mục thư viện phần mềm. Mỗi dịch vụ đặt tên bản sao khác nhau. Kết quả không có cảnh báo chưa đủ để khẳng định mọi tài liệu đều chính xác.

## Hỏi đáp

<details>
<summary>Tôi có thể dùng những ngôn ngữ nào?</summary>

Bạn có thể chọn riêng ngôn ngữ trao đổi, ghi hồ sơ và viết sản phẩm. AI dựa vào lựa chọn của bạn, tin nhắn và tài liệu để đề xuất. Nếu chưa có căn cứ, AI đề xuất tiếng Anh. Bạn có thể đổi sau. Giữ nguyên tên kỹ thuật, các nhãn `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` và các giá trị `open`, `closed`, `none` bằng tiếng Anh.

</details>

<details>
<summary>Nếu tôi đã có quy tắc riêng hoặc đang dùng bộ nhớ của ứng dụng thì sao?</summary>

Bạn vẫn có thể dùng bộ nhớ của ứng dụng. Hồ sơ trong thư mục còn giúp đồng nghiệp hoặc ứng dụng khác đọc được kế hoạch. Khi thiết lập, AI cần trình bày cách giữ lại hướng dẫn cũ và xử lý trường hợp trùng tên tệp. Hãy xem kỹ trước khi đồng ý.

</details>

<details>
<summary>Làm thế nào để cập nhật hoặc gỡ tiện ích?</summary>

Chạy `npx skills update project-logbook -g` hoặc thay thư mục tiện ích bằng bản trong tệp ZIP mới. Trong từng dự án, nhập `project-logbook check` để xem [các quy tắc thay đổi](skills/project-logbook/CHANGELOG.md). Chỉ phê duyệt những thay đổi bạn muốn.

Để gỡ tiện ích, chạy `npx skills remove project-logbook -g` hoặc xóa thư mục cài đặt. Hồ sơ dự án vẫn còn. Nếu muốn ngừng dùng nhật ký, hãy lưu lại các quyết định và khôi phục hướng dẫn trước đây rồi chỉ xóa những tệp đã tạo riêng cho nhật ký.

</details>

## Đóng góp

Bạn có thể [báo lỗi](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) bằng tiếng Việt hoặc tiếng Anh. Hãy nêu yêu cầu, kết quả thực tế và kết quả mong đợi. Dùng ví dụ giả định, bỏ tên riêng, đường dẫn cá nhân và nội dung dự án.

[Hướng dẫn đóng góp](CONTRIBUTING.md) · [Các tình huống thử nghiệm](tests/trials/README.md)

## Nguồn ý tưởng

- Hỏi theo từng lượt, câu nào cũng kèm câu trả lời đề xuất: theo `grilling` trong [bộ skill của Matt Pocock](https://github.com/mattpocock/skills).
- Ghi lại cả những cách đã thử mà không thành công: theo [project-handoff](https://github.com/davidefornelli/project-handoff-skill). Dùng một agent chưa biết gì để thử phần vừa thiết lập: theo [project-harness](https://github.com/petar-nauka/project-harness).
- Đánh số phiên bản kèm bước cập nhật: theo [yao-meta-skill](https://github.com/yaojingang/yao-meta-skill). Biến mỗi lỗi thành một tình huống thử: theo [dao-skill](https://github.com/gnipbao/dao-skill).

Câu hỏi dùng để thử một agent chưa biết gì về dự án được phỏng theo project-harness. Quy tắc "sự việc thì agent tự tìm, quyết định thì thuộc về bạn" được phỏng theo `grilling`. Cả năm dự án đều dùng giấy phép MIT. Ngoài ra chúng tôi không chép văn bản hay mã nguồn nào.

## Giấy phép

[MIT](LICENSE)
