# Phân tích lỗi hàm `play_now`

1. **Sau lần gọi đầu tiên, danh sách in ra đúng thứ tự nhưng số bài là 5:**
   - Dòng lệnh `playlist.add_first(code)` đã tăng `playlist.size` thêm `1`.
   - Khi gỡ node `ZM003` bằng `prev.next = prev.next.next`, hàm đã không giảm `playlist.size` đi `1` (thiếu dòng `playlist.size -= 1`) để bù lại.

2. **Ở lần gọi thứ hai (`ZM004` đang đứng cuối), `tail` trỏ tới đâu và cần thêm gì:**
   - Sau khi gỡ `ZM004` khỏi cuối danh sách, `playlist.tail` vẫn trỏ tới node `ZM004` cũ (lúc này đã bị tách khỏi chuỗi liên kết từ `head`).
   - Cần thêm kiểm tra cập nhật `tail` về node đứng trước ngay trước khi gỡ node:
     ```python
     if prev.next is playlist.tail:
         playlist.tail = prev
     ```

3. **Ở lần gọi thứ ba (`ZM004` đang ở đầu):**
   - Vòng `while` bắt đầu từ `prev = playlist.head` và chỉ kiểm tra `prev.next.value == code`, nên **không bao giờ xét tới node `head`**.
   - Vì không tìm thấy `ZM004` ở các node phía sau nên không có node nào bị gỡ, nhưng hàm vẫn chạy tiếp xuống `playlist.add_first("ZM004")`, khiến bài `ZM004` bị thêm vào đầu một lần nữa và xuất hiện 2 lần trong danh sách.

4. **Ở lần gọi với `ZM999` (bài không có trong danh sách):**
   - Vòng `while prev.next is not None:` duyệt lần lượt đến node cuối cùng rồi kết thúc tự nhiên khi `prev.next` là `None`.
   - Do không có bước kiểm tra xem đã tìm thấy bài hay chưa, chương trình vẫn chạy tiếp xuống `playlist.add_first("ZM999")` (thêm bài lạ vào đầu danh sách) và luôn `return True`.

5. **Vì sao `ZM005` không xuất hiện khi duyệt từ `head` dù `add_last` đã chạy:**
   - Do ở lần gọi thứ hai, `playlist.tail` không được lùi về `ZM002` mà vẫn trỏ tới node `ZM004` cũ đã bị gỡ khỏi danh sách.
   - Khi gọi `playlist.add_last("ZM005")`, node `ZM005` được nối vào sau node `ZM004` cũ đó, tách rời khỏi chuỗi bắt đầu từ `head` (`ZM004 -> ZM003 -> ZM001 -> ZM002 -> None`). Vì vậy duyệt từ `head` không thấy `ZM005`.

6. **Vì sao gọi `play_now` trên danh sách rỗng báo `AttributeError`:**
   - Với danh sách rỗng, `playlist.head` là `None`, nên `prev = playlist.head` cũng mang giá trị `None`.
   - Khi vào điều kiện `while prev.next is not None:`, Python truy cập thuộc tính `.next` trên `None`, gây lỗi `AttributeError: 'NoneType' object has no attribute 'next'`.

7. **Thứ tự các trường hợp `play_now` cần kiểm tra và giá trị trả về:**
   1. **Danh sách rỗng** (`playlist.head is None`): không làm gì, trả về `False`.
   2. **Bài đã ở đầu danh sách** (`playlist.head.value == code`): giữ nguyên danh sách, trả về `True`.
   3. **Duyệt các node sau `head` (`prev.next`) để tìm `code`:**
      - **Tìm thấy:** cập nhật `playlist.tail = prev` nếu node cần gỡ là `playlist.tail`, gỡ node khỏi liên kết (`prev.next = prev.next.next`), giảm `playlist.size -= 1`, gọi `playlist.add_first(code)`, rồi trả về `True`.
      - **Duyệt hết không thấy:** giữ nguyên danh sách, trả về `False`.

8. **Độ phức tạp thời gian (Big-O) của `play_now`:**
   - Độ phức tạp thời gian là **$O(n)$**, với $n$ là số bài trong danh sách.
   - Phần quyết định chi phí này là vòng lặp `while` duyệt tuần tự qua các node để tìm bài có mã `code` (trường hợp xấu nhất phải đi qua toàn bộ $n$ node khi bài nằm ở cuối hoặc không có trong danh sách). Các thao tác còn lại như đổi con trỏ liên kết, cập nhật `tail`, giảm `size` và `add_first` đều chỉ tốn $O(1)$.
