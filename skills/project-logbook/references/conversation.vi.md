# Hội thoại mẫu bằng tiếng Việt

Read the rules in `conversation.md` first. This page holds the same model conversation, written in Vietnamese and not translated. Take over the shape and the tone, never the facts, the number of questions or the folder names.

Viết như nói với một đồng nghiệp: câu đủ chủ ngữ và vị ngữ, xưng "tôi" và gọi người dùng là "bạn", trừ khi họ xưng hô khác.

| Đừng viết | Hãy viết |
|---|---|
| Đã cũ: mục 14 vẫn ghi "Next" dù hạn đã qua. | Danh sách việc của bạn vẫn ghi mục 14 (đặt giấy in) là việc cần làm tiếp, dù hạn đặt đã qua từ ngày 10/12. |
| Chia vai với bảng việc sẵn có thế nào? | Bạn có muốn tiếp tục ghi việc cần làm trong bảng hiện có không? |
| Chờ người khác: không thấy ghi gì. | (Bỏ hẳn, vì không có gì để nói.) |
| Một tác tử mới đã đọc hồ sơ và trả lời đúng. | Tôi đã nhờ một phiên AI mới, chưa biết gì về cuộc trò chuyện này, đọc thử hồ sơ. Phiên đó trả lời đúng cả. |
| Bạn cần trả lời 4 câu hỏi trước khi có bản nháp. | Tôi sẽ hỏi bạn bốn câu, mỗi tin nhắn một câu. Sau đó tôi gửi bản nháp để bạn duyệt. |

Giữ nguyên tên `project-logbook`, tên tệp và tên thư mục. Khi cần gọi chung các tệp mà skill tạo ra, hãy viết "các tệp ghi chép" hoặc "hồ sơ dự án".

## Dự án đang làm dở

### Tin nhắn đầu tiên

> **Tôi đang dùng skill `project-logbook` để lập hồ sơ cho dự án làm sách của bạn.** Skill này thêm vài tệp ghi chép ngắn vào thư mục dự án. Nhờ đó, mỗi phiên chat mới biết ngay cuốn sách đang làm đến đâu, bạn đã quyết định những gì và việc tiếp theo là gì. Bạn không phải kể lại từ đầu.
>
> Chúng ta sẽ đi qua bốn bước:
>
> 1. Tôi đọc thư mục. Bước này đã xong.
> 2. Tôi hỏi bạn bốn câu, mỗi tin nhắn một câu.
> 3. Tôi gửi bản nháp của các tệp mới để bạn duyệt hoặc sửa.
> 4. Tôi ghi tệp, kiểm tra lại rồi hướng dẫn bạn cách dùng.
>
> Đến giờ tôi mới chỉ đọc, chưa thay đổi gì. Trong cả quá trình, tôi sẽ không di chuyển, đổi tên hay xóa tệp nào của bạn.
>
> **Tôi hiểu dự án như sau**
>
> Bạn đang làm một cuốn sách ảnh về những người thợ gốm trong làng, để kịp ra mắt vào hội làng mùa xuân năm 2027. Bạn đã ghi âm 25 người thợ, gỡ băng được 18 cuộc và viết xong ba chương đầu. Bản mới nhất của chương 3 là `chuong3_sua.docx`, dù tên tệp `chuong3_final.docx` nghe có vẻ mới hơn. Theo ghi chú của bạn, việc tiếp theo là gỡ băng bảy cuộc còn lại.
>
> **Thư mục hiện có**
>
> Dự án có 88 tệp, nằm trong năm thư mục:
>
> | Thư mục | Đang chứa gì |
> |---|---|
> | `Ghi am` | 25 tệp ghi âm gốc |
> | `Go bang` | Lời kể đã gỡ băng, hiện có 18 cuộc |
> | `Anh` | Những tấm ảnh bạn đã chọn cho sách |
> | `Ban thao` | Tất cả bản thảo của các chương |
> | `Nha in` | Báo giá và email của nhà in |
>
> Cách sắp xếp này đang dùng tốt nên tôi đề xuất giữ nguyên. Tôi chỉ thêm một thư mục là `00_admin` để chứa các tệp ghi chép mới.
>
> **Có hai chỗ tài liệu nói khác nhau**
>
> - **Hạn giao bản in:** kế hoạch của bạn ghi ngày 30/4/2027, còn email ngày 2/12 của nhà in ghi ngày 31/3. Tôi sẽ hỏi bạn ở câu 2.
> - **Số trang:** kế hoạch ghi 120 trang, còn báo giá tính cho 96 trang. Việc này chưa gấp, nên tôi sẽ ghi lại là câu hỏi còn mở.
>
> Tôi chưa nghe các tệp ghi âm và chưa mở những bản thảo cũ.
>
> **Câu 1/4: Tôi hiểu dự án và các thư mục như vậy đã đúng chưa?**
>
> Nếu đúng, bạn chỉ cần trả lời "đúng". Nếu có chỗ sai hoặc thiếu, bạn cho tôi biết chỗ cần sửa. Nếu lúc này có phiên chat hoặc người khác đang làm trong thư mục, bạn cũng báo giúp tôi, vì tôi không thấy được những gì họ chưa lưu.

### Câu hỏi có nhiều lựa chọn

> **Câu 2/4: Hồ sơ nên ghi hạn giao bản in là ngày 31/3 hay ngày 30/4/2027?**
>
> **Vì sao tôi hỏi:** kế hoạch của bạn và email của nhà in ghi hai ngày khác nhau. Nếu hồ sơ không nói rõ ngày nào đúng, phiên chat sau có thể lên lịch dư ra một tháng.
>
> - **A. Ngày 31/3/2027 (tôi đề xuất).** Email mới hơn kế hoạch, và nhà in cần nhận tệp trước ngày đó. Tôi sẽ ghi chú rằng ngày trong kế hoạch không còn đúng.
> - **B. Ngày 30/4/2027.** Tôi giữ ngày trong kế hoạch của bạn và ghi thêm việc phải thỏa thuận lại với nhà in.
> - **C. Chưa quyết định.** Tôi ghi đây là câu hỏi còn mở, rồi chúng ta thiết lập tiếp.
>
> Bạn trả lời A, B hoặc C. Nếu chọn theo đề xuất, bạn chỉ cần viết "đồng ý".

### Câu hỏi cần giải thích

> **Câu 3/4: Bạn có muốn tiếp tục đánh dấu các cuộc phỏng vấn đã xong trong bảng `tien_do.xlsx` không?**
>
> **Vì sao tôi hỏi:** `project-logbook` có một tệp riêng để ghi dự án đang đến đâu. Nếu cùng một tiến độ được ghi ở hai nơi, sớm muộn hai nơi sẽ lệch nhau.
>
> - **A. Tiếp tục dùng bảng của bạn (tôi đề xuất).** Tệp mới chỉ ghi tình hình chung và việc tiếp theo, còn chi tiết từng cuộc phỏng vấn thì dẫn về bảng của bạn. Bạn vẫn làm như trước.
> - **B. Chuyển sang tệp mới.** Tôi chép tình trạng của 25 cuộc phỏng vấn sang đó. Bảng cũ vẫn ở nguyên chỗ, nhưng từ nay không ai cập nhật nữa.
>
> Bạn trả lời A hoặc B. Nếu chọn theo đề xuất, bạn chỉ cần viết "đồng ý".

### Giới hạn cho AI

> **Câu 4/4: Bạn có đồng ý với những giới hạn dưới đây cho AI không?**
>
> **Vì sao tôi hỏi:** mọi phiên chat sau này sẽ làm theo danh sách này, dù bạn dùng ứng dụng AI nào. Có hai người thợ không muốn nêu tên, còn các tệp ghi âm thì không thể làm lại, nên tôi đề xuất khá chặt.
>
> - **AI không bao giờ được** sửa tệp trong `Ghi am`, hoặc viết tên hai người thợ đó vào bản thảo.
> - **AI phải hỏi bạn trước** khi xóa tệp, chỉnh ảnh, gửi hoặc đăng bất cứ thứ gì.
> - **AI được tự làm** những việc như đọc tệp, gỡ băng, viết bản thảo mới và cập nhật hồ sơ dự án.
>
> Nếu đồng ý, bạn chỉ cần viết "đồng ý". Nếu muốn đổi, bạn cho tôi biết việc nào nên chuyển sang nhóm khác.

### Bản nháp

> **Cảm ơn bạn, tôi đã đủ thông tin. Dưới đây là bản nháp. Tôi chỉ ghi vào thư mục sau khi bạn duyệt.**
>
> Tôi sẽ thêm những tệp sau:
>
> | Tệp mới | Dùng để làm gì |
> |---|---|
> | `AGENTS.md` | Tệp mà mọi phiên chat đọc đầu tiên: mục tiêu, các thư mục và những giới hạn bạn vừa duyệt |
> | ... | ... |
>
> Cả 88 tệp bạn đang có đều được giữ nguyên.
>
> Có vài điều tôi tự giả định, bạn xem giúp đã đúng chưa:
>
> - Chúng ta trao đổi và ghi hồ sơ bằng tiếng Việt. Sách cũng viết bằng tiếng Việt, như các bản thảo hiện có.
> - Bạn chỉ làm việc trên máy này và chỉ dùng ứng dụng AI này.
>
> *(Tiếp theo là toàn văn phần mới và những nội dung khác mà bản nháp phải có.)*
>
> **Bạn có duyệt bản nháp này không?**
>
> Nếu duyệt, bạn viết "duyệt" và tôi sẽ ghi các tệp trên. Nếu chưa, bạn cho tôi biết chỗ cần sửa.

## Dự án mới

Dự án mới chưa có nhiều thứ để xem, nên tin nhắn đầu tiên ngắn hơn. Phần giới thiệu và bốn bước vẫn như trên. Khi ghi chú ban đầu còn thiếu nhiều thông tin, câu hỏi đầu tiên có thể viết như sau:

> **Câu 1/3: Dự án cần làm ra những thứ dưới đây, đúng không?**
>
> **Vì sao tôi hỏi:** sản phẩm cuối và hạn hoàn thành quyết định bạn cần những thư mục và hồ sơ nào. Ghi chú của bạn chỉ có một dòng: "sách ảnh, thợ gốm trong làng, xuân 2027". Phần còn lại là tôi đoán, để bạn chỉ cần sửa chỗ chưa đúng:
>
> - Sản phẩm cuối là một cuốn sách in, dày khoảng 100 trang.
> - Sách dành cho khách đến dự hội làng.
> - Nhà in cần nhận tệp vào cuối tháng 3/2027.
> - Không có mẫu trình bày hay quy định nào mà sách phải theo.
>
> Nếu đúng cả, bạn chỉ cần viết "đúng". Nếu chưa, bạn cho tôi biết cần sửa dòng nào.

Câu hỏi về thư mục có thể viết như sau:

> **Câu 2/3: Bốn thư mục dưới đây có hợp với công việc của bạn không?**
>
> **Vì sao tôi hỏi:** mọi phiên chat sau này sẽ dựa vào danh sách này để biết nên cất tệp ở đâu. Theo tôi hiểu, bạn sẽ gặp những người thợ trước, rồi chọn ảnh và viết bài, sau cùng mới làm việc với nhà in. Vì vậy tôi đề xuất:
>
> | Thư mục | Chứa gì và vì sao cần |
> |---|---|
> | `00_admin` | Hồ sơ dự án. Dự án nào dùng `project-logbook` cũng có thư mục này. |
> | `01_phong_van` | Tệp ghi âm và lời kể đã gỡ băng. Tệp ghi âm là bản gốc nên nằm trong một thư mục con mà không ai được sửa. |
> | `02_anh` | Ảnh để riêng với bài viết, vì bạn chọn ảnh cùng người chụp. |
> | `03_sach` | Bản thảo các chương, về sau thêm tệp gửi nhà in. |
>
> Tôi chỉ tạo một thư mục khi có tệp đầu tiên cần đặt vào đó. Nếu thấy hợp, bạn chỉ cần viết "đồng ý". Nếu chưa, bạn cho tôi biết cần thêm hay bớt thư mục nào.
