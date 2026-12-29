<div align="center">

# Project Logbook

**Mở phiên chat mới, giữ vững bối cảnh và quy trình làm việc.**

Một tiện ích mở rộng ("skill") cho các ứng dụng AI làm việc trực tiếp trong thư mục dự án, ưu tiên cho **Claude**, **ChatGPT Codex** và **Google Antigravity**. Quy tắc làm việc, quyết định đã chốt, tiến độ hiện tại và nhật ký từng phiên đều nằm trong các tệp văn bản ngay tại thư mục đó. Nhờ vậy, mỗi phiên chat mới có thể làm tiếp một nghiên cứu hay báo cáo dài ngày theo đúng bối cảnh và quy trình đang có.

[Vấn đề](#vì-sao-dự-án-dài-ngày-với-ai-dễ-đứt-mạch) | [Dự án đang làm dở](#dự-án-của-bạn-đang-làm-dở) | [Cách vận hành](#cách-vận-hành) | [Ví dụ](#một-ví-dụ-ngắn) | [Cài đặt và dùng thử](#cài-đặt-và-dùng-thử) | [Giới hạn](#những-giới-hạn-cần-biết-trước) | [English](README.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![Giấy phép MIT](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/story-vi-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/story-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-vi-wide-dark.svg">
  <img src="docs/images/story-vi-wide-light.svg" alt="Thư mục dự án trên máy tính hoặc đám mây được giữ nguyên qua Phiên 1, Phiên 2 và Phiên 3. Đầu mỗi phiên, AI đọc AGENTS.md, STATUS.md và DECISIONS.md; trong phiên, AI làm việc theo quy trình và mở nhật ký; cuối phiên, AI cập nhật tiến độ và đóng nhật ký để phiên sau nối mạch ngay cả khi đổi công cụ AI.">
</picture>
</p>

## Vì sao dự án dài ngày với AI dễ đứt mạch?

Một bài nghiên cứu, cuộc khảo sát hay báo cáo thường kéo dài nhiều tuần, qua hàng chục phiên chat riêng biệt. Nếu trong thư mục dự án không có gì được ghi lại, bốn rắc rối sau sẽ lặp đi lặp lại:

- 🔁 **Bàn giao thủ công sau mỗi phiên:** Phiên chat càng dài càng tốn token và chậm dần nên bạn phải đóng lại. Lần nào bạn cũng nhờ AI tóm tắt bối cảnh, tệp quan trọng, tiến độ và bước tiếp theo để dán sang phiên sau.
- 🧭 **Trôi ngữ cảnh (context drift):** Mỗi phiên mới nhớ chỗ này, quên chỗ kia. Bạn lại phải giải thích phạm vi, phương pháp và cách sắp xếp thư mục.
- 🔀 **Hết hạn mức, phải đổi ứng dụng AI:** Ứng dụng thứ hai chưa biết gì về dự án, và bạn phải chỉ lại từ đầu về thư mục, quy tắc và tiến độ.
- ✍️ **Tệp thay đổi giữa hai phiên:** Bạn tự sửa bản thảo, hoặc một phiên dừng giữa chừng. Phiên sau dễ làm theo thông tin cũ hoặc ghi đè lên phần bạn vừa sửa.

Project Logbook đưa những gì cần nhớ về dự án ra khỏi khung chat và ghi vào vài tệp ngắn trong thư mục dự án. Ứng dụng AI nào đọc được thư mục đều có thể làm tiếp từ đó.

## Dự án của bạn đang làm dở?

Bạn có thể thêm Project Logbook vào bất cứ lúc nào. Chỉ cần gõ `project-logbook setup` ngay trong thư mục dự án hiện có.

- **Phần được thêm:** vài tệp hồ sơ trong `00_admin` và một đoạn ngắn ở đầu `AGENTS.md` để dẫn mỗi phiên chat mới đến các tệp đó. Quy tắc bạn tự viết vẫn nằm bên dưới, nguyên văn từng chữ.
- **Phần được giữ nguyên:** thư mục, tên tệp, bản thảo, dữ liệu và script của bạn. Khi thiết lập, AI không di chuyển, đổi tên hay xóa gì.
- **Việc của bạn:** AI đọc kế hoạch, ghi chú và các bản thảo mới nhất, rồi mô tả dự án và các thư mục theo cách AI hiểu: việc nào đã xong, tệp nào đang dùng, điều gì đã chốt, bước tiếp theo là gì và chỗ nào hai tệp nói khác nhau, chẳng hạn về hạn nộp. Bạn sửa lại chỗ chưa đúng và trả lời khoảng bốn câu hỏi, mỗi lần một câu. Sau đó bạn duyệt từng tệp sẽ thêm hoặc thay đổi trước khi AI ghi bất cứ thứ gì.
- **Cách hoàn tác:** Trước hết đặt lại bản sao đã lưu của các tệp quy tắc, sau đó mới xóa các tệp mới.

Khi thiết lập, AI chỉ đọc nhiều nhất 15 tài liệu nên có thể bỏ sót một quyết định cũ. AI sẽ cho bạn biết những gì chưa đọc. [Xem một ví dụ trước và sau khi thiết lập](examples/running-project.vi.md).

## Cách vận hành

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/session-vi-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/session-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-vi-wide-dark.svg">
  <img src="docs/images/session-vi-wide-light.svg" alt="Chạy project-logbook setup một lần để chốt thư mục và quy tắc. Hằng ngày, bạn cứ chat bình thường mà không cần gọi skill: AI tự đọc hồ sơ để nắm lại ngữ cảnh, kiểm tra tệp bạn tự sửa hoặc phiên chưa đóng, ghi nhật ký trước khi sửa tệp rồi đóng phiên gọn gàng để phiên sau tiếp nối ngay. Dùng project-logbook check bất cứ khi nào cần rà soát hoặc cập nhật quy tắc.">
</picture>
</p>

Project Logbook có hai lệnh là `setup` và `check`. Hằng ngày bạn không cần dùng đến lệnh nào: cứ chat như bình thường, bộ quy tắc trong thư mục sẽ hướng dẫn AI cách mở và đóng từng phiên.

| Khi nào | Bạn nhắn gì | AI làm gì |
|---|---|---|
| **Một lần, lúc bắt đầu hoặc giữa chừng** | `project-logbook setup` | Xem qua thư mục và cho bạn biết đã tìm thấy gì. Sau đó AI hỏi vài câu, mỗi tin nhắn một câu, câu nào cũng kèm đề xuất để bạn chỉ cần trả lời "đồng ý" nếu thấy hợp. AI gửi bản nháp và chờ bạn duyệt rồi mới tạo hoặc sửa tệp. |
| **Mở phiên mới** | *"Hãy tiếp tục dự án."* hoặc giao luôn việc cần làm | Đọc hồ sơ dự án, tìm phiên còn dang dở và tệp đã thay đổi từ phiên trước. Nếu bạn chỉ nhắn "tiếp tục", AI tóm tắt dự án, tiến độ, những việc còn mở, đề xuất bước tiếp theo rồi chờ bạn duyệt. Nếu bạn giao việc cụ thể, AI báo ngắn gọn trong một câu công việc đang đến đâu rồi bắt tay vào làm trong giới hạn bạn đã đặt. |
| **Đóng phiên** | Không cần nhắn gì khi đã xong việc, hoặc *"Hãy đóng phiên."* nếu muốn dừng sớm | Hoàn tất nhật ký phiên và lưu lại hiện trạng. Sau đó AI tóm tắt việc đã làm, tiến độ chung của dự án, những gì chưa kiểm tra hoặc còn mở và việc phiên sau có thể bắt đầu. Bạn không phải soạn prompt cho phiên sau nữa. |
| **Bất cứ lúc nào** | `project-logbook check` | Soát hồ sơ để tìm thời hạn mâu thuẫn nhau, việc đã xong mà vẫn ghi là chưa, quyết định bạn chưa từng duyệt và quy tắc đã cũ. AI hỏi bạn trước khi sửa. Lệnh này dùng được cả với dự án không khởi tạo bằng skill này. |

Nếu ứng dụng của bạn không tự nạp bộ quy tắc, hãy mở đầu phiên bằng câu *"Đọc AGENTS.md rồi hãy tiếp tục dự án."*

## Một ví dụ ngắn

Đây là ví dụ giả định: một cuộc khảo sát cấp tỉnh kéo dài sáu tháng, từ khâu lập bảng hỏi đến khi công bố báo cáo.

**Phiên đầu tiên: thiết lập dự án và làm sạch dữ liệu**

- **Bạn:** *"Dùng `project-logbook setup` để thiết lập thư mục và quy tắc làm việc cho dự án này."*
- **AI** đặt câu hỏi, đề xuất phương án rồi chờ. Bạn duyệt phương án, trong đó có một giới hạn dứt khoát: không ai được sửa dữ liệu khảo sát gốc trong `02_data_raw`. Sau đó bạn cùng AI làm sạch tệp dữ liệu thử và thống nhất quy tắc tính trọng số mẫu.
- **Bạn:** *"Hãy đóng phiên."*
- **AI** ghi quy tắc trọng số vào danh sách quyết định của bạn, ghi rõ tệp dữ liệu sạch nào đang dùng rồi đóng nhật ký phiên. Cuối cùng là một bản tóm tắt ngắn: đã làm gì, cuộc khảo sát đang đến đâu và bước tiếp theo là tính chỉ số.

**Vài ngày sau, trên một ứng dụng AI khác vì ứng dụng đầu đã hết hạn mức**

- **Bạn:** *"Hãy tiếp tục dự án."*
- **AI** tóm tắt mục tiêu và tiến độ của cuộc khảo sát, kèm giới hạn về dữ liệu gốc. AI chỉ ra một bảng tính bạn đã tự sửa trong thời gian đó, đề xuất bắt đầu tính chỉ số theo quy tắc trọng số đã thống nhất rồi chờ bạn đồng ý.
- Khi các bảng chỉ số đã xong, AI tự đóng nhật ký mà không cần nhắc. Bước tiếp theo lúc này là viết chương kết quả.

Mời bạn xem thêm hai ví dụ: [một báo cáo nhiều chương](examples/industry-report.vi.md), cũng là giả định, và [một phiên làm việc được ghi lại](examples) kèm đủ ba bản thảo cùng toàn bộ hội thoại (bằng tiếng Anh).

## Cài đặt và dùng thử

Bạn cần một ứng dụng AI đọc và sửa được **cùng một thư mục dự án** ở mọi phiên. Lần đầu, hãy thử trên một thư mục giả định nhỏ. Ứng dụng AI có thể gửi nội dung tệp nó đọc đến nhà cung cấp, vì vậy hãy xem quy định về dữ liệu của cơ quan trước khi mở tài liệu mật.

### 1. Cài skill

Chọn một trong các cách sau:

- **Claude Code, hoặc thẻ Code của Claude Desktop:** Dán yêu cầu này vào khung chat và xem kỹ các quyền ứng dụng xin cấp:

```text
Cài project-logbook cho mọi dự án của tôi từ
https://github.com/trongtrd/project-logbook
```

- **claude.ai hoặc Cowork, dưới dạng plugin:** Mở **Customize > Plugins > Add > Add marketplace**, nhập `trongtrd/project-logbook`, chọn **Sync** rồi thêm plugin `project-logbook`. Trước đó, hãy chắc chắn ứng dụng mở được cùng một thư mục ở mọi phiên.
- **Codex, Claude Code hoặc cả hai, bằng dòng lệnh:** Máy cần có [Node.js](https://nodejs.org) từ 22.20 trở lên. Mở Terminal trên macOS hoặc Command Prompt trên Windows (PowerShell có thể chặn `npx`) rồi chạy:

```bash
npx skills add trongtrd/project-logbook -g
```

- **Google Antigravity, hoặc cài thủ công không cần dòng lệnh:** Tải [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip), giải nén rồi đặt thư mục `project-logbook` vào thư mục skill của ứng dụng:

| Ứng dụng | Thư mục skill |
|---|---|
| **Claude Code**, Claude Desktop (thẻ Code) | `~/.claude/skills/` |
| **Codex**, ChatGPT Desktop có Codex | `~/.agents/skills/` |
| **[Google Antigravity](https://antigravity.google/docs/customization-discovery/)** | `~/.agents/skills/` hoặc `~/.gemini/config/skills/` |
| Cowork, claude.ai | Thêm plugin như trên, hoặc [tải tệp ZIP lên](https://support.claude.com/en/articles/12512180-use-skills-in-claude) thay vì chép thư mục. Trước đó, hãy chắc chắn ứng dụng mở được cùng một thư mục ở mọi phiên. |

<details>
<summary>Thư mục <code>~</code> nằm ở đâu trên Windows và macOS?</summary>

`~` là thư mục người dùng của bạn. Thư mục nào trong đường dẫn chưa có thì bạn tạo mới.

- **Windows:** Mở File Explorer, gõ `%USERPROFILE%` vào thanh địa chỉ rồi nhấn Enter.
- **macOS:** Mở Finder, nhấn **Command + Shift + G**, dán đường dẫn rồi nhấn Return.

Đường dẫn cuối cùng phải là `skills/project-logbook/SKILL.md`, không bị lồng hai lớp như `project-logbook/project-logbook/SKILL.md`.

</details>

### 2. Thiết lập dự án

1. **Khởi động lại ứng dụng AI**, mở thư mục gốc của dự án trong một phiên chat mới rồi hỏi:
   > *"Project-logbook có những lệnh nào? Hãy đọc skill và cho tôi biết phiên bản, đừng sửa tệp nào."*

   Câu trả lời phải nêu được `setup` và `check`.
2. **Nhắn `project-logbook setup`.** Trước khi đồng ý, hãy xem kỹ ngôn ngữ, cách chia thư mục, tài liệu gốc cần bảo vệ và những việc phải xin phép mà AI đề xuất. Nếu AI ghi tệp khi bạn chưa đồng ý, hãy dừng lại và xem những gì đã thay đổi.

### 3. Thử trong một phiên chat mới

Mở lại đúng thư mục đó trong một phiên chat mới, hoặc bằng ứng dụng AI thứ hai, rồi hỏi:
> *"Dự án này làm về gì, việc gì tuyệt đối không được làm, bước tiếp theo là gì và bạn biết điều đó từ những tệp nào?"*

Đối chiếu câu trả lời với phương án bạn đã duyệt.

## Thư mục dự án lưu những gì?

| Tệp hoặc thư mục | Nội dung |
|---|---|
| `AGENTS.md` | Mục tiêu, thư mục, giới hạn và các bước làm việc mà mọi AI phải theo. Chỉ thay đổi khi bạn đổi quy tắc. |
| `CLAUDE.md` | Đúng một dòng `@AGENTS.md`, để Claude đọc cùng bộ quy tắc. |
| `00_admin/STATUS.md` | Hiện trạng dự án: tệp đang dùng, bước tiếp theo, câu hỏi còn bỏ ngỏ. Được viết lại chứ không ghi nối thêm. |
| `00_admin/DECISIONS.md` | Những quyết định của bạn còn hiệu lực, kèm lý do và ngày chốt. |
| `00_admin/sessions/` | Mỗi phiên có sửa tệp để lại một nhật ký ngắn: đã làm gì, đã kiểm tra gì, còn lại gì. |
| `00_admin/check.py` | Một script nhỏ để tìm phiên còn dang dở và tệp đã thay đổi từ nhật ký gần nhất. Chỉ đọc, không sửa tệp. |
| `00_admin/SESSIONS.md` | Chỉ có ở dự án đang làm dở khi thêm Project Logbook: các bước làm việc trong mỗi phiên. Khi đó `AGENTS.md` chứa quy tắc riêng của bạn và dẫn đến tệp này. |
| `.codex/config.toml` | Chỉ có khi tệp quy tắc của bạn dài hơn 32 KB: một dòng để Codex nạp được toàn bộ tệp đó. |

Chỉ `00_admin` là cố định. Ở dự án mới, các thư mục khác tùy theo công việc và chỉ được tạo khi có tệp đầu tiên. Ở dự án đang làm dở, thư mục của bạn giữ nguyên như cũ. Bạn không cần thêm tài khoản, máy chủ hay Git.

## Những giới hạn cần biết trước

- **Quy tắc chỉ hướng dẫn AI, không ép được AI tuân theo và không khóa được tệp.** Mỗi lúc chỉ nên để một người hoặc một phiên chat sửa một tài liệu.
- **Công cụ không kiểm chứng nội dung.** Giữ lại phần bạn đã sửa là một việc. Con số, phép tính hay trích dẫn có đúng không vẫn cần bạn kiểm tra.
- **Việc rà soát có thể bỏ sót hoặc báo nhầm,** vì chủ yếu dựa vào thời điểm lưu tệp.

<details>
<summary>Chi tiết kỹ thuật của việc rà soát</summary>

- **Python:** Script cần Python 3.8 trở lên. Nếu máy không có, AI chỉ kiểm tra thủ công được một phần. Kết quả không có dòng bắt đầu bằng `Checked:` nghĩa là việc rà soát chưa chạy xong.
- **Thời điểm lưu:** Script có thể bỏ sót tệp bị xóa, đổi tên hoặc bản sao vẫn giữ ngày cũ. Git và phần mềm đồng bộ đám mây có thể gây báo nhầm. Từ phiên bản 1.2, tệp lưu trong vòng 60 giây so với nhật ký gần nhất được liệt kê là có thể đã sửa bên ngoài. Thêm `--all` để xem mọi đường dẫn.
- **Những dấu hiệu khác được tìm:** các dạng bản sao xung đột thường gặp khi đồng bộ đám mây, hồ sơ đã quá dài và chữ có dấu bị hỏng trên Windows. Mỗi dịch vụ đồng bộ đặt tên bản sao xung đột một kiểu nên vẫn có thể sót.
- **Phạm vi:** Script đọc mẫu nhiều nhất mười tài liệu gần đây và ba nhật ký phiên. Thư mục ẩn, thư mục bạn đã loại trừ và các thư mục thư viện phần mềm phổ biến được bỏ qua.

</details>

## Câu hỏi thường gặp

<details>
<summary>Tôi có thể dùng những ngôn ngữ nào?</summary>

Bạn có thể chọn riêng ngôn ngữ trò chuyện, ngôn ngữ của hồ sơ dự án và ngôn ngữ của sản phẩm cuối cùng, rồi đổi lại sau nếu cần. Khi thiết lập, AI dựa vào tùy chọn, tin nhắn và tài liệu của bạn để đề xuất, và dùng tiếng Anh nếu không có căn cứ nào. Tên tệp, bốn nhãn `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` cùng ba giá trị `open`, `closed`, `none` giữ nguyên tiếng Anh để `check.py` đọc được.

</details>

<details>
<summary>Nếu tôi đã có quy tắc riêng, dự án đang chạy hoặc đang dùng bộ nhớ của ứng dụng AI thì sao?</summary>

Bạn cứ dùng tiếp bộ nhớ của ứng dụng. Các tệp trong thư mục có thêm một lợi thế: chúng theo dự án sang ứng dụng khác, máy khác và đến tay đồng nghiệp. Với [dự án đang làm dở](#dự-án-của-bạn-đang-làm-dở), `project-logbook setup` giữ nguyên văn các quy tắc trong `AGENTS.md` và `CLAUDE.md` của bạn. Nếu một quy tắc trái với quy tắc của Project Logbook, AI cho bạn xem cả hai, và quy tắc của bạn được ưu tiên trừ khi bạn quyết định khác. Nếu chỉ muốn rà soát, hãy chạy `project-logbook check`.

</details>

<details>
<summary>Cập nhật hoặc gỡ Project Logbook như thế nào?</summary>

- **Cập nhật:** Chạy `npx skills update project-logbook -g`, hoặc thay thư mục skill bằng thư mục trong tệp ZIP mới nhất. Sau đó chạy `project-logbook check` trong từng dự án để xem [các thay đổi về quy tắc](skills/project-logbook/CHANGELOG.md) đặt cạnh bản cũ và chỉ duyệt những thay đổi bạn muốn.
- **Gỡ bỏ:** Chạy `npx skills remove project-logbook -g`, hoặc xóa thư mục skill. Các dự án vẫn hoạt động vì mỗi dự án giữ bộ quy tắc riêng. Nếu muốn bỏ cả nhật ký khỏi một dự án, hãy lưu lại các quyết định và quy tắc cần giữ, rồi chỉ xóa những tệp của Project Logbook.

</details>

## Đóng góp

Bạn có thể [báo lỗi](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) bằng tiếng Việt hoặc tiếng Anh. Hãy cho biết bạn đã yêu cầu gì, kết quả ra sao và bạn mong đợi điều gì. Xin dùng ví dụ giả định, bỏ tên thật, đường dẫn cá nhân và nội dung dự án.

[Hướng dẫn đóng góp](CONTRIBUTING.md) | [Các kịch bản thử nghiệm](tests/trials/README.md)

## Giấy phép

[MIT](LICENSE)
