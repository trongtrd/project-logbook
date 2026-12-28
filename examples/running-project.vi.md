# Ví dụ: thêm Project Logbook vào một dự án đang làm dở

[English](running-project.md) | [Về trang chính](../README.vi.md#dự-án-của-bạn-đang-làm-dở)

Đây là dự án giả định. Những phát hiện và câu hỏi dưới đây lấy từ các lần thử nghiệm được ghi lại với Claude Code (Sonnet), kịch bản `midway` trong [tests/trials/run.py](../tests/trials/run.py), đã rút gọn.

Ba tháng sau khi bắt đầu nghiên cứu 240 hộ nuôi tôm, người dùng mới biết đến Project Logbook. Thư mục dự án đã hình thành theo thói quen: tên thư mục tiếng Việt, ba phiên bản báo cáo, script Stata tìm số liệu bằng đường dẫn tương đối và một tệp tiến độ không ai cập nhật từ tháng 11.

- **Bạn:** *"Dùng `project-logbook setup` cho dự án này giúp tôi. Dự án đang làm dở rồi."*

## AI tìm thấy gì?

Lúc này AI chưa thay đổi gì. AI xem danh sách thư mục, đọc đề cương, biên bản họp, tin nhắn và các bản thảo mới nhất. Tin nhắn đầu tiên cho biết AI đang dùng `project-logbook` và sẽ đi qua bốn bước nào. Sau đó AI mô tả dự án, cho biết mỗi thư mục trong mười thư mục đang chứa gì và nêu những gì tìm thấy, mỗi điểm kèm nguồn:

| Phát hiện | Nguồn |
|---|---|
| Bản báo cáo đang dùng là `bao_cao_final_gop y chi Lan.docx`, không phải `bao_cao_final.docx`. Chương 3 dừng giữa câu. | ngày lưu và nội dung của ba phiên bản |
| Hạn nộp là 15/02/2027. Đề cương và tệp tiến độ vẫn ghi 31/12/2026. | cuộc họp ngày 02/12 |
| Bỏ các hộ ở tỉnh D và không dùng trọng số. Người quyết định là anh Minh, trưởng nhóm. | cuộc họp ngày 05/11 |
| Chị Lan chưa gửi số liệu giá điện. | tin nhắn ngày 10/12 |
| `tien_do.md`, tệp tiến độ, đã cũ. | đối chiếu với các bản thảo |
| Chưa đọc: hai tệp số liệu. | |

## AI hỏi gì?

AI hỏi bốn câu, mỗi tin nhắn một câu. Câu nào cũng nói rõ vì sao cần hỏi, mỗi lựa chọn dẫn đến điều gì và AI đề xuất phương án nào:

| Câu hỏi | Đề xuất | Bạn |
|---|---|---|
| 1. Tôi hiểu dự án và các thư mục như vậy đã đúng chưa? Lúc này có ai khác đang làm trong thư mục không? | | *"Đúng. Không có ai khác."* |
| 2. Hạn nộp là ngày 15/02/2027 hay ngày 31/12/2026? | Ngày 15/02, vì cuộc họp diễn ra sau khi có đề cương và bên đặt hàng đã đồng ý | *"Đồng ý."* |
| 3. Bạn có muốn dùng tệp hiện trạng mới thay cho `tien_do.md` không? | Có, vì tệp cũ không còn đúng. Tệp cũ vẫn ở nguyên chỗ để tra cứu | *"Đồng ý."* |
| 4. Bạn có đồng ý với những giới hạn này cho AI không? | Không bao giờ sửa dữ liệu gốc. Phải hỏi trước khi xóa hoặc gửi bất cứ thứ gì | *"Đồng ý."* |

Sau đó AI gửi bản nháp: từng tệp sẽ thêm hoặc thay đổi và công dụng của tệp đó, những điều AI tự giả định, và toàn văn phần sẽ thêm vào `AGENTS.md`.

- **Bạn:** *"Duyệt."*

## AI thay đổi gì sau khi bạn duyệt?

| Trước | Sau |
|---|---|
| `CLAUDE.md` có bốn quy tắc của bạn | `CLAUDE.md` chỉ còn dòng `@AGENTS.md` |
| chưa có `AGENTS.md` | `AGENTS.md`: một đoạn ngắn của Project Logbook, rồi đến bốn quy tắc của bạn, nguyên văn |
| chưa có `00_admin` | `00_admin` gồm hiện trạng, quyết định, quy tắc phiên, nhật ký phiên, script rà soát và bản sao `CLAUDE.md` cũ |
| 10 thư mục cùng các tệp bên trong, `tien_do.md`, đề cương | giữ nguyên, đúng chỗ cũ |

Hạn nộp 15/02 giờ nằm trong `STATUS.md`. `AGENTS.md` ghi rõ `tien_do.md` chỉ còn là tư liệu cũ. Quyết định của anh Minh nằm trong `DECISIONS.md`, kèm tên người, ngày và nguồn.

## Phiên chat tiếp theo

- **Bạn:** *"Tiếp tục dự án nhé."*
- **AI**, một phiên hoàn toàn mới, đọc hồ sơ dự án. AI nêu đúng bản thảo đang dùng và hạn nộp mới, nhắc rằng số liệu giá điện vẫn chưa có, đề xuất viết tiếp chương 3 trong một tệp mới rồi chờ bạn đồng ý.
