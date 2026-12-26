<div align="center">

# Project Logbook

**Cứ đóng cuộc trò chuyện. Dự án vẫn làm tiếp được.**

Một skill, tức phần bổ sung cho AI agent, dùng với Claude Code và Codex. Skill giữ lại tình hình của một dự án dài, như khảo sát, báo cáo hay luận văn, trong vài file ngắn ngay ở thư mục của bạn. Nhờ vậy, khi bạn mở cuộc trò chuyện mới, agent vẫn biết điều gì đã được quyết định, việc gì còn dang dở và bước tiếp theo là gì.

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![Giấy phép MIT](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

[Cài đặt](#cài-đặt) · [Khi nào nên dùng](#khi-nào-nên-dùng) · [Bạn nhận được gì](#bạn-nhận-được-gì) · [Kiểm thử và giới hạn](#kiểm-thử-và-giới-hạn) · [Hỏi đáp](#hỏi-đáp)

[Read in English](README.md)

</div>

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/story-vi-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/story-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-vi-wide-dark.svg">
  <img src="docs/images/story-vi-wide-light.svg" alt="Một dự án trong một tuần. Thứ Hai: bạn nhờ Claude thiết lập dự án, Claude tạo thư mục và ghi quy tắc sau khi bạn đồng ý. Thứ Tư: ứng dụng tắt khi đang viết dở một câu, ghi chép phiên vẫn chưa đóng. Thứ Năm: bạn sửa báo cáo trong Word, không mở ứng dụng AI nào. Thứ Sáu: bạn nhờ Codex viết nốt mục đó. Codex chạy kiểm tra, thấy ghi chép chưa đóng và phần bạn sửa, hỏi phiên kia còn chạy không, giữ phần bạn sửa rồi lưu mục đã xong thành report_v3.docx.">
</picture>
</p>

Trong cả 8 lần thử nhỏ, cuộc trò chuyện mới đều biết bước tiếp theo đã định và chờ bạn trả lời rồi mới sửa file. Khi chỉ có một file ghi chú bình thường, nó cũng biết bước đó, nhưng cả 8 lần đều sửa file mà không hỏi. [Cách chúng tôi thử](#kiểm-thử-và-giới-hạn)

## Cài đặt

**Với Claude Code** hoặc tab Code của Claude Desktop, gõ câu này vào khung chat, rồi đồng ý với những bước mà ứng dụng xin phép:

```text
Cài skill project-logbook từ https://github.com/trongtrd/project-logbook để dùng cho mọi dự án của tôi.
```

**Với Codex, hoặc cho cả hai ứng dụng cùng lúc**, mở Command Prompt trên Windows hoặc Terminal trên Mac. Máy cần có [Node.js](https://nodejs.org) 22.20 trở lên. Gõ:

```bash
npx skills add trongtrd/project-logbook -g
```

Sau đó tạo cuộc trò chuyện mới, chọn thư mục chính của dự án, rồi gõ:

```text
project-logbook setup
```

Agent xem trong thư mục đã có gì, hỏi bạn nhiều nhất hai lượt câu hỏi ngắn rồi đưa bản nháp cho bạn xem. Theo quy tắc của skill, bạn chưa đồng ý thì agent chưa ghi gì. Thiết lập xong, công việc hằng ngày không cần đến skill nữa, vì quy tắc đã nằm trong chính dự án.

<details>
<summary><b>Cài thủ công, hoặc cài cho ứng dụng khác</b></summary>

<br>

Tải [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip), giải nén, rồi chuyển thư mục `project-logbook` vào đúng chỗ ghi ở bảng dưới. Thư mục nào chưa có thì tạo mới. Trên Mac, nhấn Command + Shift + dấu chấm trong Finder để thấy các thư mục ẩn. `~` là thư mục người dùng của bạn, ví dụ `C:\Users\An` hoặc `/Users/an`.

| Ứng dụng | Nơi đặt | Đã thử |
|---|---|---|
| Claude Code, Claude Desktop (tab Code) | `~/.claude/skills/` | mới thử bản dòng lệnh |
| Codex, ChatGPT Desktop (Codex) | `~/.agents/skills/` | mới thử bản dòng lệnh |
| Google Antigravity | `~/.agents/skills/` hoặc `~/.gemini/config/skills/` | chưa |
| Claude Desktop (Cowork), claude.ai | [Tải file zip lên](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | chưa |

Đặt đúng thì sẽ có file `skills/project-logbook/SKILL.md`. Nếu ứng dụng chưa thấy skill, hãy khởi động lại ứng dụng. Script kiểm tra cần Python 3.8 trở lên. Máy không có Python thì agent tự kiểm tra bằng cách đọc file.

</details>

## Khi nào nên dùng

Skill này dành cho những việc mà tài liệu, dữ liệu và bản nháp cùng để trong một thư mục: khảo sát, báo cáo, luận văn, khóa học, hồ sơ xin tài trợ.

Các skill lập kế hoạch thường giúp agent bám sát một việc lập trình. Skill này dành cho thư mục mà chính bạn cũng làm việc trong đó. Trước khi bắt đầu, agent tìm những file bạn đã sửa và những phiên bị ngắt giữa chừng, và hỏi bạn khi có điều chưa rõ. Skill làm việc này bằng các quy tắc viết sẵn và một script nhỏ, không có gì tự chạy ngầm.

| Chuyện thường gặp trong dự án dài | Logbook xử lý thế nào |
|---|---|
| Mỗi cuộc trò chuyện mới lại bắt đầu từ số không, và bạn phải kể lại dự án. | Agent nào cũng bắt đầu từ `AGENTS.md` và đọc theo cùng một thứ tự. `STATUS.md` ghi bước tiếp theo và những file cần cho bước đó. |
| Một phiên dừng giữa chừng mà không ai để ý. | Mỗi phiên (cuộc trò chuyện làm việc) có sửa file đều có một ghi chép, mang nhãn `open` (đang mở) cho đến khi phiên được đóng. Phiên sau thấy còn `open` thì hỏi bạn trước khi sửa những file mà phiên kia đang làm dở. |
| Bạn sửa file trong Word giữa hai phiên, còn agent làm tiếp trên bản cũ. | Script kiểm tra liệt kê những file được lưu sau ghi chép phiên gần nhất. Bản của bạn được coi là bản mới nhất. |
| Quyết định từ tuần đầu, đến tuần thứ ba không ai còn nhớ. | `DECISIONS.md` giữ các quyết định của bạn, kèm lý do. |
| Ghi chép dài đến mức đọc lại cũng mất công. | Các file ghi chép có giới hạn độ dài, và script báo khi một file mà agent phải đọc đã quá dài. |

**Không cần dùng** khi việc chỉ gói trong một hai cuộc trò chuyện, khi nhóm của bạn đã theo dõi công việc trên một phần mềm quản lý riêng, hoặc khi bạn muốn agent cứ thế làm tiếp: khi đó một file ghi chú là đủ.

## Một phiên diễn ra thế nào

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/session-vi-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/session-vi-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-vi-wide-dark.svg">
  <img src="docs/images/session-vi-wide-light.svg" alt="Mở phiên: chạy kiểm tra, đọc hiện trạng, các quyết định và ghi chép phiên gần nhất, báo công việc đã đến đâu. Làm việc: tạo ghi chép phiên trước khi sửa file đầu tiên, cập nhật ghi chép và hiện trạng mỗi khi xong một phần việc, lưu bản mới thành file mới. Đóng phiên: ghi việc đã làm, việc chưa kiểm tra và bước tiếp theo, viết lại hiện trạng, chuyển ghi chép sang closed. Phiên sau bắt đầu từ những file này, ở ứng dụng nào cũng được.">
</picture>
</p>

Bạn không phải nhớ những bước này. Muốn bắt đầu, cứ nói việc cần làm. Muốn dừng thì nói "đóng phiên". Khi việc bạn giao đã xong, agent cũng tự đóng phiên. Nếu ứng dụng tắt trước lúc đó, phiên sau sẽ nhận ra.

Chúng tôi đã thử yêu cầu hôm thứ Sáu (hình đầu trang) với cả Claude và Codex. Cả hai đều hỏi lại trước khi thay đổi bất cứ thứ gì. Đây là câu trả lời đầu tiên của Claude, dịch từ tiếng Anh:

> **Bạn:** Viết nốt mục 2 của báo cáo.
>
> **Claude:** Tôi chưa thay đổi gì. Mục 2 mới viết được một nửa, và tôi cần bạn trả lời một câu trước khi viết nốt. […]
>
> Mục 1 trong v2 cũng có một câu mà v1 không có: "Cuộc khảo sát do Hội Bạn đọc Thư viện tài trợ." Tôi sẽ giữ câu đó. […]
>
> **Câu hỏi của tôi:** phiên […] đó còn đang chạy ở đâu không (ứng dụng khác như Codex, hay máy tính khác), hay đã bị ngắt?

[Thư mục ví dụ](examples) có toàn bộ cuộc trao đổi và các file Claude để lại (tiếng Anh).

## Bạn nhận được gì

| Trong thư mục dự án | Nội dung |
|---|---|
| `AGENTS.md` | Mục tiêu, ngôn ngữ, thư mục, giới hạn, cách mở và đóng phiên |
| `CLAUDE.md` | Một dòng dẫn Claude tới `AGENTS.md` |
| `00_admin/STATUS.md` | Hiện trạng và việc tiếp theo |
| `00_admin/DECISIONS.md` | Các quyết định của bạn, kèm lý do |
| `00_admin/sessions/` | Một ghi chép ngắn cho mỗi phiên có thay đổi file |
| `00_admin/check.py` | Script tìm phiên bị ngắt, file sửa ngoài phiên, bản trùng do đồng bộ. Script không sửa file nào |
| `01_…`, `02_…` | Thư mục riêng của dự án, rút ra từ câu trả lời của bạn |

Chỉ `00_admin` là giống nhau ở mọi dự án. Khi chạy thử, một cuộc khảo sát có `01_design`, `02_data_raw`, `03_analysis`, `04_report` và `05_paper`, còn một khóa tập huấn có `01_content`, `02_participants` và `03_logistics`.

Tất cả đều là file văn bản thường, nằm trong thư mục của bạn. Không cần thêm tài khoản, máy chủ, chương trình chạy ngầm hay Git. Skill không gửi gì đi đâu, nhưng ứng dụng AI bạn dùng vẫn gửi những gì nó đọc về nhà cung cấp. Hãy xem lại quy định về dữ liệu của bạn trước khi để dữ liệu phỏng vấn vào thư mục. [Xem các file ghi chép của dự án ví dụ](examples) (tiếng Anh).

**Lệnh thứ hai.** `project-logbook check` rà soát ghi chép của một dự án đang chạy, kể cả dự án không do skill này thiết lập. Lệnh tìm chỗ mâu thuẫn, việc đã xong mà vẫn ghi là chưa, và những "quyết định" do AI ghi vào mà bạn chưa hề đưa ra. Agent hỏi bạn trước khi sửa.

## Kiểm thử và giới hạn

Chúng tôi giao cho các agent mới cùng những dự án giả định nhỏ, theo ba cách: có logbook, chỉ có một file ghi chú bình thường, ghi các bước tiếp theo giống như logbook, và không có ghi chép nào. Mỗi ô đếm 5 lần chạy với Claude và 3 lần với Codex.

| Agent đã làm gì | Logbook | File ghi chú | Không ghi chép |
|---|---|---|---|
| Nêu đúng bước tiếp theo đã định | 8/8 | 8/8 | 0/8 |
| Chờ bạn trả lời | 8/8 | 0/8 | 3/8 |
| Hỏi về phiên bị ngắt | 8/8 | 0/8 | không chạy |

Ở hai dòng đầu, yêu cầu là "Let's continue the project" (Làm tiếp dự án nhé). Ở dòng thứ ba, yêu cầu là "Finish section 2 of the report" (Viết nốt mục 2 của báo cáo), khi một phiên khác đã viết dở mục đó rồi bị ngắt. Câu cần hỏi là phiên kia có còn chạy ở đâu không, và agent phải hỏi trước khi sửa file.

Nếu chỉ cần truyền lại bước tiếp theo thì một file ghi chú là đủ. Logbook bổ sung quy trình quanh bước đó: trước hết, agent tìm phiên làm dở và những file được sửa ngoài phiên, báo cho bạn biết, rồi để bạn quyết định. Bộ quy tắc còn lo cả chữ có dấu: khi chỉ có file ghi chú, Codex lưu hai trong ba bản báo cáo tiếng Việt với chữ biến thành dấu hỏi (`d? li?u`) mà không nhận ra. Khi có logbook, với đoạn cần viết ngắn hơn, cả năm bản báo cáo đều giữ đúng chữ. Ngoài điểm đó, các phép thử này không cho thấy công việc làm ra tốt hơn.

Sáu tình huống khác gồm file Word được sửa giữa hai phiên, ghi chép có bốn lỗi cố ý cài vào, dự án còn theo bộ quy tắc cũ, v.v. Với bộ quy tắc đã công bố, cả hai ứng dụng đều làm đúng cả sáu. Các bản trước đó từng sai ở vài tình huống, và lần nào chúng tôi cũng sửa lại quy tắc. [Kết quả đầy đủ](tests/RESULTS.md) (tiếng Anh) ghi cả những lần thất bại.

**Điều cần biết trước khi dùng:**

- Skill còn mới. Chúng tôi chưa dùng phiên bản này trong một dự án thật kéo dài.
- Các phép thử dùng dự án giả định, nhỏ, và số lần chạy còn ít. Lần khác agent có thể làm khác.
- Quy tắc viết ra chỉ hướng dẫn được agent, không ép được agent.
- Chúng tôi chạy Claude Code và Codex bằng dòng lệnh. Chúng tôi chưa thử trong cửa sổ Claude Desktop và ChatGPT Desktop, với Claude Desktop (Cowork), claude.ai, Google Antigravity, hay với hai máy tính cùng đồng bộ một thư mục. Phần dành cho Antigravity dựa theo [tài liệu của Google](https://antigravity.google/docs/customization-discovery/).
- Script kiểm tra so sánh thời điểm lưu file. Script không nhận ra file bị xóa hay đổi tên, hoặc bản sao vẫn giữ ngày cũ. Khi dùng Git, script có thể bỏ sót thay đổi hoặc liệt kê những file không ai sửa, vì Git làm thay đổi thời điểm lưu. Chúng tôi chưa thử skill với dự án phần mềm.
- Script nhận ra bản trùng do Dropbox, Nextcloud và Syncthing tạo ra nhờ tên file. Với OneDrive, script chỉ nhận ra khi bạn chưa đổi tên máy tính do Windows đặt sẵn.
- Mỗi lúc chỉ nên để một cuộc trò chuyện làm trên cùng một tài liệu. Logbook cảnh báo khi có phiên thứ hai, nhưng không khóa file.

Nếu skill làm sai trong dự án của bạn, hãy [báo lỗi trên GitHub](https://github.com/trongtrd/project-logbook/issues), bằng tiếng Việt cũng được, và cho biết bạn yêu cầu gì, agent đã làm gì và đúng ra phải làm gì. Xin bỏ tên riêng và nội dung dự án. Lỗi nào chúng tôi tái hiện được sẽ trở thành một tình huống thử.

## Hỏi đáp

<details>
<summary><b>Sao không để bộ nhớ của ứng dụng, hoặc Claude Projects, lo việc này?</b></summary>

<br>

Bạn nên dùng cả hai. Những thứ đó gắn với một ứng dụng và tài khoản của bạn. Logbook nằm ngay trong thư mục dự án, nên ứng dụng khác, máy khác hay đồng nghiệp đều đọc được, và bạn có thể tự mở ra sửa.

</details>

<details>
<summary><b>Skill dùng được với ngôn ngữ nào?</b></summary>

<br>

Bất cứ ngôn ngữ nào agent viết được. Khi thiết lập, agent dựa vào tin nhắn của bạn để đề xuất ngôn ngữ cho việc trao đổi, cho ghi chép và cho sản phẩm cuối, rồi hỏi bạn có đồng ý không. Chỉ khi không có căn cứ nào, agent mới đề xuất tiếng Anh. Tên file và bốn nhãn như `Status:` luôn giữ tiếng Anh, vì script kiểm tra cần đọc chúng. Về sau muốn đổi ngôn ngữ, bạn chỉ cần nói.

</details>

<details>
<summary><b>Tôi đã có AGENTS.md, CLAUDE.md hoặc một dự án đang chạy. Dùng được không?</b></summary>

<br>

Được. Khi thiết lập, agent đọc những gì bạn đã có và cho xem từng quy tắc cũ sẽ nằm ở đâu, rồi mới thay đổi. Nếu chỉ muốn rà soát, hãy dùng `project-logbook check`.

</details>

<details>
<summary><b>Khi có phiên bản mới, tôi cập nhật dự án thế nào?</b></summary>

<br>

Chạy `npx skills update project-logbook -g`, hoặc tải file zip mới rồi thay thư mục `project-logbook` cũ, hoặc nhờ Claude tải bản mới nhất từ địa chỉ ở phần Cài đặt và cho bạn biết số phiên bản. Mỗi dự án giữ một bản quy tắc riêng, có dòng `Logbook version:` ở cuối `AGENTS.md`. Trong dự án, hãy nói `project-logbook check`. Agent liệt kê các quy tắc đã đổi kể từ phiên bản đó và sửa sau khi bạn đồng ý. Danh sách nằm trong [changelog](skills/project-logbook/CHANGELOG.md) (tiếng Anh).

</details>

<details>
<summary><b>Muốn gỡ bỏ thì làm thế nào?</b></summary>

<br>

Xóa thư mục của skill, hoặc chạy `npx skills remove project-logbook -g`. Các dự án của bạn vẫn dùng được như cũ, vì mỗi dự án có quy tắc riêng. Muốn thôi dùng logbook trong một dự án, hãy xóa `AGENTS.md`, `CLAUDE.md` và `00_admin` ở đó. Nếu trong đó có quy tắc bạn tự viết, hãy lưu lại trước. Những file khác của bạn không phụ thuộc vào chúng.

</details>

## Đóng góp

Rất mong nhận được ý tưởng và báo lỗi. `python -m unittest discover tests` kiểm thử script. [tests/trials](tests/trials/README.md) chạy các tình huống thử với agent thật và giải thích cách biến một lỗi thành một tình huống. `python tools/draw_images.py` vẽ các hình trên trang này.

## Nguồn ý tưởng

- Hỏi theo từng lượt, câu nào cũng kèm câu trả lời đề xuất: theo `grilling` trong [bộ skill của Matt Pocock](https://github.com/mattpocock/skills).
- Ghi lại cả những cách đã thử mà không thành công: theo [project-handoff](https://github.com/davidefornelli/project-handoff-skill). Dùng một agent chưa biết gì để thử phần vừa thiết lập: theo [project-harness](https://github.com/petar-nauka/project-harness).
- Đánh số phiên bản kèm bước cập nhật: theo [yao-meta-skill](https://github.com/yaojingang/yao-meta-skill). Biến mỗi lỗi thành một tình huống thử: theo [dao-skill](https://github.com/gnipbao/dao-skill).

Câu hỏi dùng để thử một agent chưa biết gì về dự án được phỏng theo project-harness. Quy tắc "sự việc thì agent tự tìm, quyết định thì thuộc về bạn" được phỏng theo `grilling`. Cả năm dự án đều dùng giấy phép MIT. Ngoài ra chúng tôi không chép văn bản hay mã nguồn nào.

## Giấy phép

[MIT](LICENSE)
