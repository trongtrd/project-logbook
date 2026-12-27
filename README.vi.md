<div align="center">

# Project Logbook

**Mở phiên chat mới, giữ vững bối cảnh và quy trình làm việc.**

Một tiện ích mở rộng ("skill") dành cho các trợ lý AI làm việc trực tiếp trên thư mục dự án, ưu tiên cho **Claude**, **ChatGPT Codex** và **Google Antigravity**, đồng thời bất kỳ công cụ AI nào đọc được thư mục của bạn đều có thể sử dụng. Project Logbook lưu toàn bộ quy tắc, quyết định đã chốt, tiến độ hiện tại và nhật ký phiên bằng tệp văn bản ngay trong thư mục dự án, giúp mỗi phiên chat mới nối tiếp công việc mượt mà mà không quên ngữ cảnh hay lệch quy trình.

[Cài đặt và dùng thử](#cài-đặt-và-dùng-thử) | [Cách vận hành](#cách-vận-hành) | [Ví dụ thực tế](#hình-dung-trong-công-việc-thực-tế) | [English](README.md)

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

## Vì sao làm nghiên cứu dài ngày với AI rất dễ đứt mạch?

Một dự án khảo sát hay báo cáo nghiên cứu thường kéo dài nhiều tuần qua hàng chục phiên chat riêng biệt. Bốn rắc rối quen thuộc rất dễ xảy ra:

- 🔁 **Lặp đi lặp lại prompt bàn giao cuối mỗi phiên:** Khi phiên chat kéo dài, AI tốn nhiều token hơn và chạy chậm dần nên bạn chủ động đóng phiên để mở phiên mới. Lần nào bạn cũng phải nhắc AI tóm tắt ngữ cảnh, liệt kê tệp quan trọng, tiến độ hiện tại và soạn câu mở đầu cho phiên sau.
- 🧭 **Trôi ngữ cảnh giữa các phiên (context drift):** Mở khung chat mới, AI nhớ chỗ này nhưng lại quên chỗ khác. Bạn phải nhắc lại phạm vi nghiên cứu, quy ước xử lý dữ liệu hay cấu trúc thư mục hết lần này tới lần khác.
- 🔀 **Hết hạn mức gói dùng và phải đổi công cụ AI:** Khi một gói AI hết lượt dùng và bạn chuyển sang công cụ AI khác giữa chừng, AI mới bước vào dự án như tờ giấy trắng, buộc bạn tốn công "dạy" lại từ đầu về bối cảnh, tệp quan trọng và tiến độ đang tới đâu.
- ✍️ **Tự chỉnh sửa tài liệu ngoài khung chat hoặc phiên cũ còn dang dở:** Giữa hai phiên, bạn tự sửa bản thảo hay bảng tính (hoặc một phiên dừng giữa chừng). Phiên sau dễ làm tiếp theo giả định cũ hoặc vô tình ghi đè phần bạn vừa chỉnh.

**Project Logbook coi chính thư mục dự án là hạ tầng lưu giữ trí nhớ ổn định.** Chỉ cần một lần thiết lập có hướng dẫn để tạo vài tệp văn bản ngắn gọn kèm một công cụ rà soát chỉ đọc. Từ đó trở đi, khung cấu trúc thư mục luôn ổn định trong khi chi tiết công việc được tích lũy và cập nhật đều đặn qua từng phiên chat.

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

| Thời điểm | Bạn cần làm gì | AI sẽ xử lý ra sao |
|---|---|---|
| **Một lần lúc bắt đầu** | Nhắn `project-logbook setup` | Xem qua thư mục hiện có, hỏi tối đa hai lượt ngắn rồi đề xuất cấu trúc thư mục và bộ quy tắc. Chỉ tạo hoặc sửa tệp sau khi bạn đồng ý. |
| **Khi mở phiên chat mới** | Nhắn *"Làm tiếp nhé"* hoặc giao việc cụ thể (không cần gọi skill) | Các ứng dụng AI đọc thư mục sẽ tự nạp `AGENTS.md`. Tệp này chỉ dẫn AI chạy kiểm tra rồi đọc `STATUS.md`, `DECISIONS.md` và nhật ký gần nhất trước khi làm gì. Nhắn *"Làm tiếp nhé"* nếu muốn AI tóm tắt tiến độ và chờ bạn chốt; giao việc cụ thể nếu muốn AI bắt tay làm trong phạm vi cho phép. (Nếu ứng dụng nào không tự đọc, bạn chỉ cần nhắn *"Đọc AGENTS.md rồi làm tiếp nhé."*) |
| **Khi kết thúc phiên** | Không cần làm gì nếu đã xong việc, hoặc nhắn *"Đóng phiên"* khi muốn dừng sớm | `AGENTS.md` quy định AI tự đóng nhật ký phiên và viết lại `STATUS.md` khi hoàn thành công việc bạn giao, đồng thời làm tương tự khi bạn nhắn *"Đóng phiên"* vì cuộc trò chuyện đã dài. Do `STATUS.md` đã ghi rõ bước tiếp theo và danh sách tệp cần đọc, bạn không cần soạn prompt mở đầu cho phiên sau nữa. |
| **Bất cứ lúc nào cần rà soát** | Nhắn `project-logbook check` | Soát lại toàn bộ dự án (kể cả dự án không thiết lập bằng skill này) để phát hiện mốc thời hạn vênh nhau, đầu việc đã xong nhưng chưa gạch, quyết định AI tự đặt ra hoặc quy tắc đã cũ, rồi hỏi bạn trước khi sửa. |

## Hình dung trong công việc thực tế

Hai tình huống dưới đây là **ví dụ giả định** minh họa cách thư mục dự án giúp công việc nghiên cứu dài ngày giữ vững mạch xuyên suốt nhiều phiên chat. Nếu muốn xem một phiên AI chạy thật kèm đủ ba bản thảo `v1`-`v3` tải về được và toàn bộ đoạn hội thoại gốc, mời bạn xem [ví dụ khảo sát thư viện](examples).

- **Dự án khảo sát và phân tích dữ liệu dài kỳ (từ thu thập dữ liệu đến công bố báo cáo)**
  Một chương trình khảo sát cấp tỉnh kéo dài nhiều tháng qua các khâu: thiết kế bảng hỏi, thu thập dữ liệu thô, làm sạch số liệu, tính toán chỉ số, viết phân tích và hoàn thiện báo cáo công bố. Các nguyên tắc nền tảng (như giữ nguyên dữ liệu gốc trong `02_data_raw`, quy tắc gán trọng số và tiêu chí loại mẫu) nằm gọn trong `AGENTS.md` và `DECISIONS.md`, còn `STATUS.md` theo dõi bộ dữ liệu đang dùng, mã phân tích và chương báo cáo đang viết dở. Khi một phiên chat đã quá dài ở khâu phân tích hay bạn đổi công cụ AI trước lúc viết báo cáo, phiên mới chỉ cần đọc thư mục để giữ đúng phương pháp, nhận ra các bảng số liệu hay bản thảo bạn vừa tự sửa và làm tiếp đúng chặng kế tiếp mà không phải giải thích lại cả quy trình.
- **Dự án viết báo cáo ngành hàng nhiều chương (nghiên cứu, chấp bút và rà soát biên tập)**
  Một báo cáo ngành hàng gồm nhiều phần nối tiếp nhau trong hai tháng: tổng hợp tài liệu nền, phỏng vấn chuyên gia, viết từng chương, giữ thống nhất văn phong trình bày và sửa qua nhiều vòng phản biện. Thay vì phải dán prompt bàn giao dài dòng cuối mỗi buổi làm việc, bạn chỉ cần đóng phiên gọn gàng sau từng chặng: `STATUS.md` cập nhật chương nào đã xong, chương nào đang chờ số liệu mới, còn `DECISIONS.md` lưu phạm vi báo cáo, thuật ngữ thống nhất và mốc thời gian chốt số liệu. Mỗi phiên chat mới đều bám đúng cấu trúc và nguyên tắc biên tập cũ, lưu bản thảo mới tách biệt bản cũ khi sửa và báo rõ nếu có tệp bạn vừa chỉnh trực tiếp giữa hai phiên.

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

## Thư mục dự án lưu giữ những gì?

| Tệp | Vai trò |
|---|---|
| `AGENTS.md` | Mục tiêu, ngôn ngữ, sơ đồ thư mục, giới hạn bắt buộc và thứ tự đọc hồ sơ khi vào phiên |
| `CLAUDE.md` | Một dòng dẫn duy nhất (`@AGENTS.md`) để Claude tuân theo đúng bộ quy tắc chung |
| `00_admin/STATUS.md` | Bản thảo hiện hành, bước tiếp theo và các câu hỏi còn mở (luôn viết gọn lại, không dồn lịch sử dài dòng) |
| `00_admin/DECISIONS.md` | Những quyết định dài hạn của bạn kèm lý do |
| `00_admin/sessions/` | Mỗi phiên có chỉnh sửa tệp được lưu thành một nhật ký ngắn |
| `00_admin/check.py` | Tệp Python 3.8+ chỉ đọc giúp kiểm tra hồ sơ, thời điểm lưu tệp, lỗi tiếng Việt và bản sao xung đột đồng bộ |

Chỉ duy nhất thư mục `00_admin` là cố định. Dự án khảo sát có thể chia theo thiết kế, dữ liệu gốc, phân tích và báo cáo; dự án báo cáo ngành hàng có thể chia theo tài liệu nguồn, quy chuẩn biên tập, bản thảo và rà soát. Các thư mục khác chỉ được tạo khi bắt đầu có tệp đầu tiên đưa vào.

Mọi hồ sơ đều là văn bản thuần túy: không cần tạo tài khoản phụ, không cần máy chủ, không có tiến trình chạy ngầm và cũng không bắt buộc dùng Git. Vì ứng dụng AI có thể gửi nội dung nó đọc lên máy chủ của nhà cung cấp, hãy kiểm tra quy định bảo mật dữ liệu của cơ quan trước khi mở tài liệu mật.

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
