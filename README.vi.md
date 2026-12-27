<div align="center">

# Project Logbook

**Đóng khung chat, giữ trọn mạch dự án.**

Một tiện ích mở rộng ("skill") dành cho các trợ lý AI làm việc trực tiếp trên thư mục dự án — ưu tiên cho **Claude**, **ChatGPT Codex** và **Google Antigravity**, đồng thời bất kỳ công cụ AI nào đọc được thư mục của bạn đều có thể sử dụng. Project Logbook lưu toàn bộ quy tắc, quyết định đã chốt, tiến độ hiện tại và nhật ký phiên bằng tệp văn bản ngay trong dự án, giúp phiên chat mới nối tiếp bài nghiên cứu, báo cáo chính sách hay bản phân tích pháp lý mà không quên ngữ cảnh hay ghi đè phần bạn tự chỉnh sửa.

[Bắt đầu nhanh](#bắt-đầu-nhanh) · [Cách vận hành](#cách-vận-hành) · [Tình huống thực tế](#hình-dung-trong-công-việc-thực-tế) · [English](README.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![Giấy phép MIT](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/story-vi-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/story-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-vi-wide-dark.svg">
  <img src="docs/images/story-vi-wide-light.svg" alt="Phiên 1 trên Claude hết lượt dùng hoặc bị ngắt khi nhật ký phiên vẫn mở. Giữa hai phiên, bạn tự sửa tài liệu bằng Word, Excel hoặc Stata. Phiên mới trên Codex hoặc Antigravity đọc hồ sơ trong thư mục dự án, phát hiện phiên chưa đóng cùng phần bạn tự sửa, hỏi xác nhận rồi lưu bản v3 giữ nguyên nội dung bạn sửa.">
</picture>
</p>

## Vì sao làm nghiên cứu dài ngày với AI rất dễ đứt mạch?

Một bài nghiên cứu kinh tế, báo cáo chính sách hay bản tư vấn pháp lý thường kéo dài nhiều tuần qua hàng chục phiên làm việc. Bốn rắc rối quen thuộc rất dễ xảy ra:

- **Trôi ngữ cảnh giữa các phiên (context drift):** Mỗi lần mở khung chat mới, AI nhớ chỗ này nhưng lại quên chỗ khác. Bạn phải nhắc đi nhắc lại phạm vi mẫu, mốc hiệu lực pháp lý hay quy ước đặt tên tệp.
- **Hết hạn mức gói dùng và phải đổi công cụ AI:** Đang làm dở trên Claude thì chạm giới hạn lượt dùng, bạn chuyển sang Codex hoặc Google Antigravity — AI mới bước vào dự án như tờ giấy trắng, buộc bạn tốn công "dạy" lại từ đầu về bối cảnh, cấu trúc thư mục, tệp nào quan trọng và tiến độ đang tới đâu.
- **Tự chỉnh sửa tài liệu ngoài khung chat:** Giữa hai phiên, bạn tự sửa bản thảo Word, cập nhật bảng tính Excel hay chỉnh lại tệp lệnh Stata. Phiên AI sau không biết điều đó nên làm tiếp theo giả định cũ hoặc vô tình ghi đè phần bạn vừa sửa.
- **Phiên làm việc bị ngắt giữa chừng:** Ứng dụng đóng đột ngột khi AI đang viết dở, khiến phiên kế tiếp không rõ phiên cũ còn đang chạy ở máy khác hay đã dừng hẳn.

**Project Logbook chuyển "trí nhớ" dự án từ khung chat về thẳng thư mục của bạn.** Chỉ cần một lần thiết lập có hướng dẫn để tạo vài tệp văn bản ngắn gọn kèm một công cụ rà soát chỉ đọc. Từ đó trở đi, bạn cứ trao đổi bình thường — bất kỳ AI mới nào mở thư mục lên cũng đọc hồ sơ theo đúng một trình tự, kiểm tra xem có tệp bạn vừa tự sửa hay phiên cũ bị ngắt không, rồi hỏi lại bạn trước khi xử lý chỗ còn mơ hồ.

## Cách vận hành

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/session-vi-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/session-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-vi-wide-dark.svg">
  <img src="docs/images/session-vi-wide-light.svg" alt="Chạy project-logbook setup một lần để chốt thư mục và quy tắc. Hằng ngày, bạn cứ chat bình thường mà không cần gọi skill: AI tự đọc hồ sơ, kiểm tra tệp tự sửa hay phiên bị ngắt, ghi nhật ký trước khi chỉnh sửa và đóng phiên để phiên sau trên Claude, Codex hoặc Antigravity tiếp nối ngay. Dùng project-logbook check bất cứ lúc nào để rà soát hoặc cập nhật quy tắc.">
</picture>
</p>

Trong công việc hằng ngày, bạn không cần nhớ lệnh đặc biệt nào. Hai lệnh của skill chỉ dùng lúc khởi tạo dự án hoặc khi cần rà soát tổng thể:

| Khi nào dùng | Bạn nhắn gì | AI sẽ làm gì |
|---|---|---|
| **Một lần lúc bắt đầu** | `project-logbook setup` | Xem qua thư mục hiện có, hỏi tối đa hai lượt ngắn rồi đề xuất cấu trúc thư mục và bộ quy tắc. Chỉ tạo hoặc sửa tệp sau khi bạn đồng ý. |
| **Làm việc hằng ngày** | Chat bình thường (không cần gọi lệnh skill) | Tệp `AGENTS.md` trong dự án tự dẫn dắt AI. Nếu bạn nhắn *"Làm tiếp nhé"*, AI đề xuất bước kế tiếp rồi chờ bạn chốt. Nếu bạn giao việc cụ thể, AI xử lý trong phạm vi cho phép sau khi làm rõ mọi phiên còn mở hoặc tệp mâu thuẫn. Nhắn *"Đóng phiên"* khi muốn nghỉ; AI cũng chủ động đóng hồ sơ khi làm xong việc được giao. |
| **Bất cứ lúc nào cần rà soát** | `project-logbook check` | Soát lại toàn bộ dự án (kể cả dự án không thiết lập bằng skill này) để phát hiện mốc thời hạn vênh nhau, đầu việc đã xong nhưng chưa gạch, quyết định AI tự đặt ra hoặc quy tắc đã cũ — rồi hỏi bạn trước khi sửa. |

## Hình dung trong công việc thực tế

Ba tình huống dưới đây là **ví dụ giả định để minh họa cách vận hành**, không phải kết quả thử nghiệm thực tế. Nếu muốn xem một phiên AI chạy thật kèm đủ ba bản thảo tải về được (`v1`–`v3`) và toàn bộ đoạn hội thoại gốc, mời bạn xem [ví dụ khảo sát thư viện](examples).

- **Kinh tế học — Bài nghiên cứu thực nghiệm về lương tối thiểu và việc làm**
  Trước đó bạn đã chốt hai nguyên tắc: loại bỏ doanh nghiệp dưới 5 lao động khỏi mô hình chính và tuyệt đối không sửa dữ liệu gốc trong `02_data_raw`. Giữa hai phiên, bạn chép bộ dữ liệu đồng tác giả mới gửi vào thư mục phân tích và tự chỉnh lại hai đoạn phương pháp nhận dạng trên Word. Khi tài khoản AI đang dùng chạm hạn mức, bạn chuyển sang một công cụ AI khác và nhắn: *"Cập nhật Bảng 2 và viết lại mục Kết quả."* AI mới đọc quyết định cũ (giữ đúng mẫu từ 5 lao động trở lên), nhận ra tệp dữ liệu cùng bản thảo Word vừa lưu mới hơn, giữ trọn phần bạn sửa trên Word trong một phiên bản bản thảo mới và liệt kê những phần bạn cần tự kiểm tra lại về mặt thống kê. *(Nếu không có hồ sơ, phiên mới rất dễ chạy nhầm toàn bộ mẫu hoặc ghi đè phần bạn vừa sửa.)*
- **Chính sách công — Báo cáo đề xuất hỗ trợ chi phí y tế đô thị**
  Hồ sơ đã chốt dùng mặt bằng ngân sách năm 2025 và ghi rõ một câu hỏi còn mở trong `STATUS.md`: lao động nhập cư chưa có đăng ký thường trú có thuộc diện thụ hưởng ở Kịch bản B hay không. Sau cuộc họp với sở ngành, bạn tự cập nhật bảng tính chi phí trên Excel. Mở phiên chat mới, bạn nhắn: *"Viết Tóm tắt điều hành cho buổi báo cáo ngày mai."* AI nhận ra bảng Excel vừa thay đổi cùng câu hỏi phạm vi thụ hưởng chưa chốt, nên nêu rõ để bạn quyết định Kịch bản B thay vì tự bịa giả định chính sách. *(Công cụ giúp theo dõi tệp thay đổi và các điểm chưa chốt, không tự thẩm định phép tính ngân sách thay bạn.)*
- **Pháp lý — Bản rà soát quy định lưu trữ dữ liệu xuyên biên giới**
  Các quyết định đã chốt giới hạn phạm vi ở quy định trong lĩnh vực tài chính ban hành trước ngày 1/1/2026 và không viện dẫn dự thảo luật như quy định có hiệu lực. Phiên trước bị ngắt khi đang viết dở phần Singapore; sau đó bạn mở Word tự sửa hai trích dẫn điều luật ở phần Việt Nam. Ở phiên mới, bạn nhắn: *"Viết nốt phần so sánh Singapore và lập bảng tổng hợp."* AI phát hiện nhật ký phiên trước vẫn mở cùng bản Word bạn vừa lưu, hỏi xác nhận phiên cũ đã dừng chưa, giữ nguyên hai trích dẫn bạn sửa trong bản thảo mới và bám đúng mốc hiệu lực 1/1/2026. *(Công cụ giúp giữ nguyên giới hạn phạm vi và phần bạn tự sửa, không thay thế việc bạn tự kiểm chứng trích dẫn pháp luật.)*

## Bắt đầu nhanh

Bạn chỉ cần một ứng dụng AI có thể đọc và sửa **cùng một thư mục dự án** qua nhiều phiên. Lần đầu làm quen, hãy thử trên một thư mục giả định nhỏ trước.

### 1. Cài đặt skill

Chọn cách cài thuận tiện nhất với bạn:

- **Claude Code (hoặc thẻ Code của Claude Desktop)** — Dán yêu cầu sau vào khung chat và xem kỹ các quyền ứng dụng xin cấp:

```text
Cài project-logbook cho mọi dự án của tôi từ
https://github.com/trongtrd/project-logbook
```

- **Codex, Claude Code hoặc cài cho cả hai qua dòng lệnh** — Nếu máy đã có [Node.js](https://nodejs.org) từ phiên bản 22.20 trở lên, mở Command Prompt trên Windows (dùng Command Prompt nếu PowerShell chặn `npx`) hoặc Terminal trên macOS rồi chạy:

```bash
npx skills add trongtrd/project-logbook -g
```

- **Google Antigravity hoặc cài thủ công (không cần dòng lệnh)** — Tải [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip) từ bản phát hành mới nhất, giải nén và đặt thư mục `project-logbook` (chứa trực tiếp tệp `SKILL.md`, tránh bị lồng thêm một lớp thư mục) vào đúng vị trí trong bảng dưới. Lưu ý rằng gói ZIP đã phát hành có thể khác với mã nguồn ở nhánh đang phát triển.

| Ứng dụng | Thư mục cài đặt hoặc thao tác | Mức độ kiểm chứng hiện tại |
|---|---|---|
| **Claude Code**, Claude Desktop (thẻ Code) | `~/.claude/skills/` | Đã thử bản dòng lệnh trên Windows (phiên bản 1.1) |
| **Codex**, ChatGPT Desktop có Codex | `~/.agents/skills/` | Đã thử bản dòng lệnh trên Windows (1.1); trên ChatGPT mới thử đọc hồ sơ thủ công |
| **[Google Antigravity](https://antigravity.google/docs/customization-discovery/)** | `~/.agents/skills/` hoặc `~/.gemini/config/skills/` | Đã thử cô lập phiên bản 1.2 qua subagent (`cold` và `story`) trên Windows; phần tự nhận diện toàn workspace và lệnh thiết lập chưa thử đầy đủ |
| Cowork, claude.ai | [Tải tệp ZIP lên](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Chưa thử; cần tự kiểm tra khả năng truy cập xuyên suốt cùng một thư mục |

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

Mở lại đúng thư mục gốc đó trong một cuộc trò chuyện hoàn toàn mới — hoặc mở bằng một ứng dụng AI khác — rồi hỏi:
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

Chỉ duy nhất thư mục `00_admin` là cố định. Dự án khảo sát có thể chia theo thiết kế, dữ liệu gốc, phân tích và báo cáo; hồ sơ pháp lý có thể chia theo văn bản nguồn, bản phân tích và hồ sơ nộp. Các thư mục khác chỉ được tạo khi bắt đầu có tệp đầu tiên đưa vào.

Mọi hồ sơ đều là văn bản thuần túy — không cần tạo tài khoản phụ, không cần máy chủ, không có tiến trình chạy ngầm và cũng không bắt buộc dùng Git. Vì ứng dụng AI có thể gửi nội dung nó đọc lên máy chủ của nhà cung cấp, hãy kiểm tra quy định bảo mật dữ liệu của cơ quan trước khi mở tài liệu mật.

## Điểm mạnh và giới hạn cần biết rõ

**Những gì công cụ làm tốt:**
- Tạo một điểm khởi đầu thống nhất cho mọi phiên chat mới — dù dùng Claude, Codex, Antigravity hay ứng dụng AI đọc thư mục khác (`AGENTS.md` → `STATUS.md` → `DECISIONS.md` → nhật ký gần nhất).
- Dùng công cụ chỉ đọc để phát hiện phiên còn dang dở (`open`), tệp được lưu sau nhật ký gần nhất, các bản sao xung đột phổ biến của dịch vụ đồng bộ đám mây và lỗi vỡ dấu tiếng Việt trên Windows.
- Giữ hồ sơ ngắn gọn bằng giới hạn số ký tự để ghi chú không phình to thành mớ hỗn độn khó đọc.

**Những giới hạn cần lưu ý trước khi tin dùng:**
- **Quy tắc chỉ mang tính hướng dẫn, không khóa tệp hay ép AI tuân thủ tuyệt đối.** Tại một thời điểm, chỉ nên để một người hoặc một phiên chat sửa cùng một tài liệu.
- **Không tự kiểm chứng số liệu, mô hình hay trích dẫn pháp lý.** Việc giữ lại phần bạn tự sửa tách biệt hoàn toàn với việc kiểm tra xem con số hay điều luật đó có đúng không.
- **Kiểm tra theo thời điểm lưu tệp vẫn có điểm mù.** Cách này có thể bỏ sót tệp bị xóa, đổi tên hoặc tệp sao chép nhưng giữ nguyên ngày cũ; thao tác trên Git hoặc phần mềm đồng bộ đám mây cũng có thể gây cảnh báo nhầm. Ở phiên bản 1.2, tệp lưu trong vòng 60 giây quanh thời điểm lưu nhật ký được gắn cờ là thay đổi có thể phát sinh bên ngoài (dùng `--all` để xem đầy đủ danh sách đường dẫn).
- **Phạm vi quét chữ và điều kiện Python.** Công cụ đọc mẫu tối đa mười tài liệu gần nhất và ba nhật ký, bỏ qua thư mục ẩn, thư mục đã loại trừ và các thư mục thư viện phần mềm phổ biến; cách đặt tên bản sao xung đột cũng khác nhau tùy dịch vụ đồng bộ. Nếu máy chưa có Python 3.8+, AI chỉ kiểm tra thủ công được một phần — và nếu kết quả chạy không có dòng `Checked:`, nghĩa là chưa thể xác nhận chương trình đã chạy xong.

**Mức độ kiểm chứng hiện tại:** Trong các lượt thử dòng lệnh trước đây trên Windows với phiên bản 1.1, cả Project Logbook lẫn tệp ghi chú thông thường đều giúp AI nêu đúng bước tiếp theo ở 8/8 lượt; với Project Logbook, AI chờ bạn đồng ý ở 8/8 lượt so với 0/8 ở tệp ghi chú thường (tuy nhiên Project Logbook có quy tắc yêu cầu chờ rất rõ, còn tệp ghi chú thường thì không, nên thử nghiệm này chưa tách riêng được tác động của cấu trúc tệp). Bộ kiểm thử tự động của nhánh 1.2 gồm 49 bài kiểm tra cho hồ sơ, kịch bản mẫu và nâng cấp, cùng hai lượt thử cô lập qua subagent trên Google Antigravity (`cold` và `story`) đạt yêu cầu trên Windows — nhưng thử nghiệm dòng lệnh trực tiếp đầy đủ cho 1.2, quy trình cài trọn vẹn trên ứng dụng desktop, dự án thật kéo dài nhiều tháng, dự án phần mềm và đồng bộ giữa hai máy tính vẫn chưa được kiểm chứng hết.

[Chi tiết kết quả thử nghiệm và các lỗi trước đây](tests/RESULTS.md) · [Hướng dẫn tự chạy lại thử nghiệm](tests/trials/README.md)

## Câu hỏi thường gặp

<details>
<summary>Tôi có thể dùng những ngôn ngữ nào?</summary>

Bạn có thể chọn riêng ngôn ngữ trao đổi, ngôn ngữ ghi hồ sơ dự án và ngôn ngữ của sản phẩm cuối cùng. Lúc thiết lập, AI dựa vào tùy chọn của bạn, tin nhắn và tài liệu sẵn có để đề xuất (mặc định là tiếng Anh nếu không có manh mối nào), và bạn luôn có thể đổi lại sau. Riêng tên tệp kỹ thuật, bốn nhãn `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` cùng ba giá trị `open`, `closed`, `none` cần giữ nguyên bằng tiếng Anh để `check.py` đọc chính xác.

</details>

<details>
<summary>Nếu tôi đã có quy tắc riêng, dự án đang chạy dở hoặc đang bật bộ nhớ (memory) của ứng dụng AI thì sao?</summary>

Bạn cứ giữ nguyên bộ nhớ sẵn có của ứng dụng AI — hồ sơ trong thư mục bổ sung thêm lợi thế là đi theo tệp sang ứng dụng khác, máy tính khác hoặc chia sẻ với đồng nghiệp. Với thư mục đã có sẵn, `project-logbook setup` sẽ đọc trước các tệp `AGENTS.md`, `CLAUDE.md` hoặc `GEMINI.md` hiện có và trình bày rõ cách giữ lại hướng dẫn cũ trước khi ghi tệp. Nếu chỉ muốn rà soát trước mà chưa thiết lập, hãy chạy `project-logbook check`.

</details>

<details>
<summary>Làm thế nào để cập nhật hoặc gỡ Project Logbook?</summary>

- **Cập nhật:** Chạy `npx skills update project-logbook -g` hoặc thay thư mục skill bằng gói ZIP mới nhất. Sau đó chạy `project-logbook check` trong từng dự án để xem bảng đối chiếu [các thay đổi quy tắc](skills/project-logbook/CHANGELOG.md) và chỉ duyệt những thay đổi bạn muốn áp dụng.
- **Gỡ bỏ:** Chạy `npx skills remove project-logbook -g` hoặc xóa thư mục skill đã cài. Các dự án cũ vẫn chạy bình thường vì mỗi dự án tự lưu bộ quy tắc riêng. Nếu muốn dừng dùng nhật ký trong một dự án, hãy sao lưu các quyết định hoặc quy tắc riêng rồi mới xóa những tệp do Project Logbook tạo ra.

</details>

## Đóng góp

Bạn có thể [báo lỗi](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) bằng tiếng Việt hoặc tiếng Anh. Hãy mô tả yêu cầu bạn gửi, kết quả thực tế và điều bạn mong đợi — dùng ví dụ giả định, bỏ tên thật, đường dẫn cá nhân và nội dung dự án.

[Hướng dẫn đóng góp](CONTRIBUTING.md) · [Các kịch bản thử nghiệm](tests/trials/README.md)

## Nguồn ý tưởng

- Hỏi theo từng lượt, mỗi câu kèm phương án đề xuất: lấy cảm hứng từ `grilling` trong [bộ skill của Matt Pocock](https://github.com/mattpocock/skills).
- Ghi lại cả những hướng đã thử nhưng không thành: theo [project-handoff](https://github.com/davidefornelli/project-handoff-skill); kiểm tra thiết lập mới bằng một agent chưa từng biết cuộc trò chuyện trước đó: theo [project-harness](https://github.com/petar-nauka/project-harness).
- Đánh số phiên bản kèm bước kiểm tra cập nhật: theo [yao-meta-skill](https://github.com/yaojingang/yao-meta-skill); biến mỗi lỗi thực tế thành một bài kiểm thử: theo [dao-skill](https://github.com/gnipbao/dao-skill).

Câu hỏi kiểm tra dành cho agent mới được phỏng theo project-harness, còn nguyên tắc "sự việc do AI tự tìm, quyết định thuộc về người dùng" được phỏng theo `grilling`. Cả năm dự án đều phát hành theo giấy phép MIT; không có đoạn văn bản hay mã nguồn nào khác được sao chép.

## Giấy phép

[MIT](LICENSE)
