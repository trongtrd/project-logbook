<div align="center">

# Project Logbook

**Mở phiên chat mới, giữ vững bối cảnh và quy trình làm việc.**

Một tiện ích mở rộng ("skill") dành cho các trợ lý AI làm việc trực tiếp trên thư mục dự án, ưu tiên cho **Claude**, **ChatGPT Codex** và **Google Antigravity**, đồng thời bất kỳ công cụ AI nào đọc được thư mục của bạn đều có thể sử dụng. Project Logbook lưu toàn bộ quy tắc làm việc, quyết định đã chốt, tiến độ hiện tại và nhật ký phiên bằng tệp văn bản ngay trong thư mục dự án, giúp mỗi phiên chat mới nối tiếp công việc mượt mà mà không quên ngữ cảnh hay lệch quy trình.

[Thư mục dự án lưu gì](#thư-mục-dự-án-lưu-giữ-những-gì) | [Cách vận hành](#cách-vận-hành) | [Ví dụ thực tế](#hình-dung-trong-công-việc-thực-tế) | [Cài đặt và dùng thử](#cài-đặt-và-dùng-thử) | [English](README.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![Giấy phép MIT](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/story-vi-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/story-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-vi-wide-dark.svg">
  <img src="docs/images/story-vi-wide-light.svg" alt="Thư mục dự án trên máy tính hoặc đám mây đóng vai trò hạ tầng cấu trúc ổn định xuyên suốt Phiên 1, Phiên 2 và Phiên 3. Đầu mỗi phiên, AI đọc AGENTS.md, STATUS.md và DECISIONS.md; trong phiên, AI làm việc theo quy trình và mở nhật ký; cuối phiên, AI cập nhật tiến độ và đóng nhật ký để phiên sau nối mạch ngay cả khi đổi công cụ AI.">
</picture>
</p>

## Thư mục dự án lưu giữ những gì?

Project Logbook coi chính thư mục dự án là hạ tầng lưu giữ trí nhớ ổn định. Các cuộc trò chuyện có thể đóng mở liên tục, nhưng sáu tệp văn bản ngắn gọn dưới đây giúp mọi phiên AI bám đúng một mạch công việc:

- **`AGENTS.md` (Quy tắc chung và quy trình làm việc):** Được tạo một lần lúc thiết lập và chỉ chỉnh lại khi bạn đổi quy tắc. Tệp này ghi rõ mục tiêu dự án, sản phẩm đầu ra, ngôn ngữ sử dụng, sơ đồ thư mục, các giới hạn bắt buộc (những gì AI tuyệt đối không được sửa, xóa hay gửi ra ngoài) và trình tự từng bước mà mọi AI phải làm khi mở phiên, làm việc và đóng phiên.
- **`CLAUDE.md` (Tệp dẫn một dòng cho Claude):** Chỉ chứa duy nhất dòng `@AGENTS.md`, giúp Claude đọc đúng bộ quy tắc dùng chung với Codex, Antigravity và các công cụ AI đọc thư mục khác.
- **`00_admin/STATUS.md` (Bức tranh hiện tại của dự án):** Được viết lại sau mỗi phiên để luôn phản ánh đúng thực trạng lúc này thay vì dồn lịch sử dài dòng. Tệp liệt kê các bản thảo và tệp đang sử dụng, danh sách bước tiếp theo (kèm chính xác tệp nào cần đọc cho từng bước), các câu hỏi đang chờ bạn quyết định và những đầu việc đang đợi người khác.
- **`00_admin/DECISIONS.md` (Các quyết định dài hạn đã chốt):** Chỉ ghi lại những quyết định do chính bạn phê duyệt mà các phiên sau phải tuân theo, kèm lý do và ngày chốt (ví dụ quy tắc chọn mẫu, thuật ngữ thống nhất hay mốc thời gian cắt dữ liệu). Khi một quyết định thay đổi, nội dung cũ được chuyển sang `00_admin/archive/` để AI không nhầm giữa quy định cũ và mới.
- **`00_admin/sessions/` (Nhật ký ngắn cho từng phiên có sửa tệp):** Lưu tệp mẫu `_template.md` cùng một nhật ký ngắn gắn mốc thời gian cho mỗi phiên làm việc có chỉnh sửa tệp. Mỗi nhật ký ghi rõ trạng thái phiên (`open` hoặc `closed`), đầu việc đã thực hiện, tệp đã thay đổi, phần đã kiểm tra và chưa kiểm tra, những hướng thử không thành công cùng mọi tệp bạn tự sửa bên ngoài khung chat.
- **`00_admin/check.py` (Công cụ rà soát chỉ đọc):** Một tệp Python 3.8+ nhỏ gọn chỉ đọc thư mục và không bao giờ tự ghi đè dữ liệu. Đầu và cuối mỗi phiên, công cụ này kiểm tra xem có nhật ký phiên nào còn mở, tệp nào được lưu mới hơn nhật ký gần nhất, bản sao xung đột đồng bộ đám mây, hồ sơ vượt giới hạn độ dài hay lỗi vỡ dấu tiếng Việt trên Windows hay không.

Chỉ duy nhất thư mục `00_admin` là cố định. Các thư mục còn lại hoàn toàn tùy theo dự án của bạn (chẳng hạn thiết kế, dữ liệu gốc, phân tích và báo cáo cho một cuộc khảo sát; hoặc tài liệu nguồn, quy chuẩn trình bày, bản thảo và rà soát cho một báo cáo ngành hàng) và chỉ được tạo khi có tệp đầu tiên đưa vào.

Mọi hồ sơ đều là văn bản thuần túy: bạn không cần tạo tài khoản phụ, không cần máy chủ, không có tiến trình chạy ngầm và không bắt buộc dùng Git. Vì ứng dụng AI có thể gửi nội dung đã đọc lên máy chủ của nhà cung cấp, hãy kiểm tra quy định bảo mật dữ liệu của cơ quan trước khi mở tài liệu mật.

## Vì sao làm nghiên cứu dài ngày với AI rất dễ đứt mạch?

Một dự án khảo sát hay báo cáo nghiên cứu thường kéo dài nhiều tuần qua hàng chục phiên chat riêng biệt. Nếu không có hồ sơ chung ngay trong thư mục, bốn rắc rối quen thuộc sẽ lặp đi lặp lại:

- 🔁 **Lặp đi lặp lại prompt bàn giao cuối mỗi phiên:** Khi phiên chat kéo dài, AI tốn nhiều token hơn và chạy chậm dần nên bạn chủ động đóng phiên để mở phiên mới. Lần nào bạn cũng phải nhắc AI tóm tắt ngữ cảnh, liệt kê tệp quan trọng, tiến độ hiện tại và soạn câu mở đầu cho phiên sau.
- 🧭 **Trôi ngữ cảnh giữa các phiên (context drift):** Mở khung chat mới, AI nhớ chỗ này nhưng lại quên chỗ khác. Bạn phải nhắc lại phạm vi nghiên cứu, quy ước xử lý dữ liệu hay cấu trúc thư mục hết lần này tới lần khác.
- 🔀 **Hết hạn mức gói dùng và phải đổi công cụ AI:** Khi một gói AI hết lượt dùng và bạn chuyển sang công cụ AI khác giữa chừng, AI mới bước vào dự án như tờ giấy trắng, buộc bạn tốn công "dạy" lại từ đầu về sơ đồ thư mục, quy tắc và tiến độ đang tới đâu.
- ✍️ **Tự chỉnh sửa tài liệu ngoài khung chat hoặc phiên cũ còn dang dở:** Giữa hai phiên, bạn tự sửa bản thảo hay bảng tính (hoặc một phiên dừng giữa chừng). Phiên sau dễ làm tiếp theo giả định cũ hoặc vô tình ghi đè phần bạn vừa chỉnh.

Project Logbook giải quyết bốn vấn đề này bằng cách đưa trí nhớ dự án ra khỏi khung chat tạm thời và đặt vào bộ hồ sơ văn bản nêu trên. Cấu trúc thư mục giữ nguyên ổn định trong khi chi tiết công việc được cập nhật gọn gàng sau từng phiên.

## Cách vận hành

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/session-vi-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/session-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-vi-wide-dark.svg">
  <img src="docs/images/session-vi-wide-light.svg" alt="Chạy project-logbook setup một lần để chốt thư mục và quy tắc. Hằng ngày, bạn cứ chat bình thường mà không cần gọi skill: AI tự đọc hồ sơ để nắm lại ngữ cảnh, kiểm tra tệp bạn tự sửa hoặc phiên chưa đóng, ghi nhật ký trước khi sửa tệp rồi đóng phiên gọn gàng để phiên sau tiếp nối ngay. Dùng project-logbook check bất cứ khi nào cần rà soát hoặc cập nhật quy tắc.">
</picture>
</p>

Project Logbook là **một skill gồm hai lệnh** (`setup` và `check`). Trong công việc hằng ngày, bạn không cần gọi lệnh skill nào để mở phiên hay đóng phiên:

| Giai đoạn | Bạn cần nhắn gì | Điều gì sẽ diễn ra |
|---|---|---|
| **Một lần lúc bắt đầu** | `project-logbook setup` | AI xem qua thư mục hiện có, hỏi tối đa hai lượt ngắn rồi đề xuất cấu trúc thư mục và bộ quy tắc. AI chỉ tạo hoặc sửa tệp sau khi bạn đồng ý. |
| **Khi mở phiên chat mới** | *"Hãy tiếp tục dự án."* hoặc giao việc cụ thể (không cần gọi skill) | Các ứng dụng AI đọc thư mục sẽ tự nạp `AGENTS.md`. Tệp này chỉ dẫn AI chạy kiểm tra rồi đọc `STATUS.md`, `DECISIONS.md` và nhật ký gần nhất trước khi làm gì. Nhắn *"Hãy tiếp tục dự án."* nếu muốn AI tóm tắt tiến độ và chờ bạn chốt; giao việc cụ thể nếu muốn AI bắt tay làm trong phạm vi cho phép. (Nếu ứng dụng nào không tự nạp, bạn chỉ cần nhắn *"Đọc AGENTS.md rồi hãy tiếp tục dự án."*) |
| **Khi kết thúc phiên** | Không cần làm gì nếu đã xong việc, hoặc nhắn *"Hãy đóng phiên."* khi muốn dừng sớm | `AGENTS.md` quy định AI tự đóng nhật ký phiên và viết lại `STATUS.md` khi hoàn thành công việc bạn giao, đồng thời làm tương tự khi bạn nhắn *"Hãy đóng phiên."* vì cuộc trò chuyện đã dài. Do `STATUS.md` đã ghi rõ bước tiếp theo và danh sách tệp cần đọc, bạn không cần soạn prompt mở đầu cho phiên sau nữa. |
| **Bất cứ lúc nào cần rà soát** | `project-logbook check` | Soát lại toàn bộ dự án (kể cả dự án không thiết lập bằng skill này) để phát hiện mốc thời hạn vênh nhau, đầu việc đã xong nhưng chưa gạch, quyết định AI tự đặt ra hoặc quy tắc đã cũ, rồi hỏi bạn trước khi sửa. |

## Hình dung trong công việc thực tế

Hai tình huống dưới đây là **ví dụ giả định** tách bạch rõ câu prompt bạn gửi và phần AI xử lý, giúp bạn hình dung cách một dự án bắt đầu bằng lệnh `setup` rồi tiếp nối mượt mà sang các phiên sau. Nếu muốn xem một phiên AI chạy thật kèm đủ ba bản thảo `v1`-`v3` tải về được và toàn bộ đoạn hội thoại gốc, mời bạn xem [ví dụ khảo sát thư viện](examples).

### Ví dụ 1: Dự án khảo sát và phân tích dữ liệu dài kỳ (từ thu thập dữ liệu đến công bố báo cáo)

Một chương trình khảo sát cấp tỉnh kéo dài sáu tháng qua các khâu thiết kế bảng hỏi, thu thập dữ liệu thô, làm sạch số liệu, tính toán chỉ số và xuất bản báo cáo cuối cùng.

- **Phiên 1 (Khởi tạo dự án và hoàn tất khâu xử lý dữ liệu đầu tiên):**
  - **Prompt mở đầu:** *"Dùng skill `project-logbook setup` để bắt đầu thiết lập cấu trúc thư mục và quy trình làm việc cho dự án này."*
  - **AI xử lý:** Xem qua thư mục, hỏi hai lượt ngắn và chờ bạn duyệt trước khi tạo `AGENTS.md`, `STATUS.md`, `DECISIONS.md` cùng `00_admin/`. Bạn chốt quy định giữ nguyên dữ liệu gốc trong `02_data_raw` ở chế độ chỉ đọc. Sau đó bạn cùng AI làm sạch tệp dữ liệu thử và thống nhất quy tắc gán trọng số mẫu.
  - **Prompt kết thúc (khi phiên chat đã dài):** *"Hãy đóng phiên."*
  - **AI xử lý:** Tự ghi quy tắc gán trọng số bạn vừa duyệt vào `DECISIONS.md`, cập nhật `STATUS.md` với tệp dữ liệu sạch hiện hành và bước tiếp theo (tính điểm chỉ số), đánh dấu nhật ký phiên là `closed` rồi chạy `check.py` để phiên sau sẵn sàng tiếp quản.
- **Phiên 2 (Mở lại vài ngày sau, hoặc chuyển sang công cụ AI khác khi hết hạn mức):**
  - **Prompt mở đầu:** *"Hãy tiếp tục dự án."* (Hoặc *"Đọc AGENTS.md rồi hãy tiếp tục dự án."* nếu ứng dụng không tự nạp `AGENTS.md`.)
  - **AI xử lý:** Đọc bộ hồ sơ trong thư mục, xác nhận lại quy tắc trọng số cùng giới hạn không sửa `02_data_raw`, báo rõ nếu phát hiện bảng số liệu nào bạn vừa tự sửa giữa hai phiên rồi đề xuất bắt đầu khâu tính chỉ số và chờ bạn gật đầu.
  - **Prompt kết thúc:** Không cần nhắn thêm khi bảng chỉ số đã xong (AI tự đóng nhật ký và cập nhật `STATUS.md` sang bước viết chương kết quả), hoặc chỉ cần nhắn *"Hãy đóng phiên."* nếu bạn muốn dừng sớm.

### Ví dụ 2: Dự án viết báo cáo ngành hàng nhiều chương (từ concept note đến rà soát cuối cùng)

Một báo cáo ngành hàng kéo dài hai tháng bắt đầu từ xây dựng concept note và kế hoạch triển khai (implementation plan), rồi đi qua nghiên cứu nền, viết từng chương và rà soát biên tập.

- **Phiên 1 (Khởi tạo dự án: concept note và kế hoạch triển khai):**
  - **Prompt mở đầu:** *"Dùng skill `project-logbook setup` để bắt đầu thiết lập cấu trúc thư mục và quy trình làm việc cho dự án báo cáo này."*
  - **AI xử lý:** Đề xuất các thư mục cho tài liệu nguồn, mẫu trình bày, bản thảo và rà soát, rồi chỉ ghi `AGENTS.md`, `STATUS.md` và `DECISIONS.md` sau khi bạn đồng ý. Tiếp đó bạn cùng AI chốt concept note, kế hoạch triển khai, mốc thời gian chốt số liệu và quy ước thuật ngữ.
  - **Prompt kết thúc:** *"Hãy đóng phiên."*
  - **AI xử lý:** Lưu mốc chốt số liệu và quy ước thuật ngữ vào `DECISIONS.md`, cập nhật đề cương đã duyệt cùng bước tiếp theo vào `STATUS.md`, ghi các điểm cần kiểm tra thêm vào mục `Not checked` rồi đóng nhật ký phiên.
- **Phiên về sau (ví dụ Phiên 5, quay lại sau khi bạn tự sửa mục 2.1 trong Word):**
  - **Prompt mở đầu:** *"Viết nốt mục 2.3 của Chương 2."*
  - **AI xử lý:** Chạy `check.py`, nhận ra bạn vừa tự lưu chỉnh sửa trên bản thảo Chương 2 giữa hai phiên, giữ nguyên phần bạn sửa trong một bản thảo mới mà không ghi đè tệp cũ, viết tiếp mục 2.3 theo đúng mốc số liệu cùng thuật ngữ đã chốt và tự đóng nhật ký khi hoàn thành.

## Cài đặt và dùng thử

Bạn chỉ cần một ứng dụng AI có thể đọc và sửa **cùng một thư mục dự án** qua nhiều phiên. Lần đầu làm quen, hãy thử trên một thư mục giả định nhỏ trước.

### 1. Cài đặt skill

Chọn cách cài thuận tiện nhất với bạn:

- **Claude Code (hoặc thẻ Code của Claude Desktop):** Dán yêu cầu sau vào khung chat và xem kỹ các quyền ứng dụng xin cấp:

```text
Cài project-logbook cho mọi dự án của tôi từ
https://github.com/trongtrd/project-logbook
```

- **Codex, Claude Code hoặc cài cho cả hai qua dòng lệnh:** Nếu máy đã có [Node.js](https://nodejs.org) từ phiên bản 22.20 trở lên, mở Command Prompt trên Windows (dùng Command Prompt nếu PowerShell chặn `npx`) hoặc Terminal trên macOS rồi chạy:

```bash
npx skills add trongtrd/project-logbook -g
```

- **Google Antigravity hoặc cài thủ công (không cần dòng lệnh):** Tải [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip) từ bản phát hành mới nhất, giải nén và đặt thư mục `project-logbook` (chứa trực tiếp tệp `SKILL.md`, tránh bị lồng thêm một lớp thư mục) vào đúng vị trí trong bảng dưới. Lưu ý rằng gói ZIP đã phát hành có thể khác với mã nguồn ở nhánh đang phát triển.

| Ứng dụng | Thư mục cài đặt hoặc thao tác |
|---|---|
| **Claude Code**, Claude Desktop (thẻ Code) | `~/.claude/skills/` |
| **Codex**, ChatGPT Desktop có Codex | `~/.agents/skills/` |
| **[Google Antigravity](https://antigravity.google/docs/customization-discovery/)** | `~/.agents/skills/` hoặc `~/.gemini/config/skills/` |
| Cowork, claude.ai | [Tải tệp ZIP lên](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (kiểm tra trước khả năng truy cập cùng thư mục qua các phiên) |

<details>
<summary>Cách mở thư mục người dùng (<code>~</code>) trên Windows và macOS</summary>

Nếu thư mục nào trong đường dẫn chưa có sẵn, bạn chỉ cần tạo mới. Ký hiệu `~` là thư mục người dùng của bạn:
- **Windows:** Mở File Explorer, gõ `%USERPROFILE%` vào thanh địa chỉ rồi nhấn Enter.
- **macOS:** Mở Finder, nhấn **Command + Shift + G**, dán đường dẫn vào rồi nhấn Return.

Đảm bảo đường dẫn cuối cùng là `skills/project-logbook/SKILL.md` (không bị lồng hai lớp như `project-logbook/project-logbook/SKILL.md`).

</details>

### 2. Kiểm tra cài đặt và thiết lập dự án

1. **Khởi động lại ứng dụng AI**, mở thư mục gốc của dự án trong một khung chat mới rồi hỏi:
   > *"Project-logbook có những lệnh nào? Hãy đọc skill và cho tôi biết phiên bản hiện tại mà không sửa tệp nào."*
   Câu trả lời đúng cần nêu đủ `setup` và `check`.
2. **Thiết lập dự án:** Nhắn `project-logbook setup`. Xem kỹ ngôn ngữ, cấu trúc thư mục, tài liệu gốc cần bảo vệ và ranh giới xin phép mà AI đề xuất trước khi đồng ý. Nếu AI tự ý tạo hay sửa tệp khi bạn chưa gật đầu, hãy dừng lại và kiểm tra ngay.

### 3. Thử nghiệm chuyển phiên (hoặc đổi sang công cụ AI khác)

Mở lại đúng thư mục gốc đó trong một cuộc trò chuyện hoàn toàn mới (hoặc mở bằng một ứng dụng AI khác) rồi hỏi:
> *"Dự án này làm về gì, việc gì tuyệt đối không được làm, bước tiếp theo là gì và bạn đọc từ những tệp nào để biết?"*

Đối chiếu câu trả lời với kế hoạch bạn vừa duyệt.

## Điểm mạnh và giới hạn cần biết rõ

**Những gì công cụ làm tốt:**
- Tạo một điểm khởi đầu thống nhất cho mọi phiên chat mới (dù dùng Claude, Codex, Antigravity hay ứng dụng AI đọc thư mục khác): `AGENTS.md` -> `STATUS.md` -> `DECISIONS.md` -> nhật ký gần nhất.
- Dùng công cụ chỉ đọc để phát hiện phiên còn dang dở (`open`), tệp được lưu sau nhật ký gần nhất, các bản sao xung đột phổ biến của dịch vụ đồng bộ đám mây và lỗi vỡ dấu tiếng Việt trên Windows.
- Giữ hồ sơ ngắn gọn bằng giới hạn số ký tự để ghi chú không phình to thành mớ hỗn độn khó đọc.

**Những giới hạn cần lưu ý trước khi tin dùng:**
- **Quy tắc chỉ mang tính hướng dẫn, không khóa tệp hay ép AI tuân thủ tuyệt đối.** Tại một thời điểm, chỉ nên để một người hoặc một phiên chat sửa cùng một tài liệu.
- **Không tự kiểm chứng số liệu, phép tính hay trích dẫn pháp lý.** Việc giữ lại phần bạn tự sửa tách biệt hoàn toàn với việc kiểm tra xem con số hay điều luật đó có đúng không.
- **Kiểm tra theo thời điểm lưu tệp vẫn có điểm mù.** Cách này có thể bỏ sót tệp bị xóa, đổi tên hoặc tệp sao chép nhưng giữ nguyên ngày cũ; thao tác trên Git hoặc phần mềm đồng bộ đám mây cũng có thể gây cảnh báo nhầm. Ở phiên bản 1.2, tệp lưu trong vòng 60 giây quanh thời điểm lưu nhật ký được gắn cờ là thay đổi có thể phát sinh bên ngoài (dùng `--all` để xem đầy đủ danh sách đường dẫn).
- **Phạm vi quét chữ và điều kiện Python.** Công cụ đọc mẫu tối đa mười tài liệu gần nhất và ba nhật ký, bỏ qua thư mục ẩn, thư mục đã loại trừ và các thư mục thư viện phần mềm phổ biến; cách đặt tên bản sao xung đột cũng khác nhau tùy dịch vụ đồng bộ. Nếu máy chưa có Python 3.8+, AI chỉ kiểm tra thủ công được một phần, và nếu kết quả chạy không có dòng `Checked:`, nghĩa là chưa thể xác nhận chương trình đã chạy xong.

## Câu hỏi thường gặp

<details>
<summary>Tôi có thể dùng những ngôn ngữ nào?</summary>

Bạn có thể chọn riêng ngôn ngữ trao đổi, ngôn ngữ ghi hồ sơ dự án và ngôn ngữ của sản phẩm cuối cùng. Lúc thiết lập, AI dựa vào tùy chọn của bạn, tin nhắn và tài liệu sẵn có để đề xuất (mặc định là tiếng Anh nếu không có manh mối nào), và bạn luôn có thể đổi lại sau. Riêng tên tệp kỹ thuật, bốn nhãn `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` cùng ba giá trị `open`, `closed`, `none` cần giữ nguyên bằng tiếng Anh để `check.py` đọc chính xác.

</details>

<details>
<summary>Nếu tôi đã có quy tắc riêng, dự án đang chạy dở hoặc đang bật bộ nhớ (memory) của ứng dụng AI thì sao?</summary>

Bạn cứ giữ nguyên bộ nhớ sẵn có của ứng dụng AI; hồ sơ trong thư mục bổ sung thêm lợi thế là đi theo tệp sang ứng dụng khác, máy tính khác hoặc chia sẻ với đồng nghiệp. Với thư mục đã có sẵn, `project-logbook setup` sẽ đọc trước các tệp `AGENTS.md`, `CLAUDE.md` hoặc `GEMINI.md` hiện có và trình bày rõ cách giữ lại hướng dẫn cũ trước khi ghi tệp. Nếu chỉ muốn rà soát trước mà chưa thiết lập, hãy chạy `project-logbook check`.

</details>

<details>
<summary>Làm thế nào để cập nhật hoặc gỡ Project Logbook?</summary>

- **Cập nhật:** Chạy `npx skills update project-logbook -g` hoặc thay thư mục skill bằng gói ZIP mới nhất. Sau đó chạy `project-logbook check` trong từng dự án để xem bảng đối chiếu [các thay đổi quy tắc](skills/project-logbook/CHANGELOG.md) và chỉ duyệt những thay đổi bạn muốn áp dụng.
- **Gỡ bỏ:** Chạy `npx skills remove project-logbook -g` hoặc xóa thư mục skill đã cài. Các dự án cũ vẫn chạy bình thường vì mỗi dự án tự lưu bộ quy tắc riêng. Nếu muốn dừng dùng nhật ký trong một dự án, hãy sao lưu các quyết định hoặc quy tắc riêng rồi mới xóa những tệp do Project Logbook tạo ra.

</details>

## Đóng góp

Bạn có thể [báo lỗi](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) bằng tiếng Việt hoặc tiếng Anh. Hãy mô tả yêu cầu bạn gửi, kết quả thực tế và điều bạn mong đợi, dùng ví dụ giả định và bỏ tên thật, đường dẫn cá nhân cũng như nội dung dự án.

[Hướng dẫn đóng góp](CONTRIBUTING.md) | [Các kịch bản thử nghiệm](tests/trials/README.md)

## Giấy phép

[MIT](LICENSE)
