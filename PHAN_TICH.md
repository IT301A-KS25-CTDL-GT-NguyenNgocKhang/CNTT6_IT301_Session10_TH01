# Phân tích kỹ thuật: Hệ thống soạn thảo tin nhắn Zalo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `ArrayStack.push(value)` | `value`: bất kỳ | Đưa giá trị mới lên đỉnh ngăn xếp, không trả về kết quả | Không có ngoại lệ |
| `ArrayStack.pop()` | Không có | Lấy ra và trả về phần tử ở đỉnh ngăn xếp | Ngăn xếp trống: `IndexError("ngăn xếp rỗng")` |
| `ArrayStack.peek()` | Không có | Xem phần tử trên đỉnh ngăn xếp mà không loại bỏ | Ngăn xếp trống: `IndexError("ngăn xếp rỗng")` |
| `ArrayStack.is_empty()` | Không có | Trả về `True` nếu ngăn xếp trống, ngược lại `False` | Không có ngoại lệ |
| `ArrayStack.size()` | Không có | Trả về tổng số phần tử hiện có trong ngăn xếp | Ngăn xếp trống trả về `0` |
| `Draft.text()` | Không có | Trả về chuỗi nội dung văn bản tin nhắn hiện thời | Tin nhắn chưa có từ nào: `(trống)` |
| `type_word(draft, text)` | `draft`: Draft; `text`: chuỗi | Loại bỏ khoảng trắng thừa ở hai đầu, nối từ vào cuối, trả về từ; in `Tin nhắn: <nội dung>` | Từ rỗng, chứa khoảng trắng hoặc vượt quá 20 ký tự: `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` |
| `delete_word(draft)` | `draft`: Draft | Gỡ bỏ từ cuối cùng, trả về từ vừa xóa; in `Đã xóa "<từ>". Tin nhắn: <nội dung>` | Tin nhắn trống rỗng: `Lỗi: Tin nhắn đang trống` |
| `undo(draft)` | `draft`: Draft | Hoàn trả trạng thái trước đó, trả về cặp `(loại thao tác, từ)`; in `Đã hoàn tác (...)` | Hết lịch sử hoàn tác: `Lỗi: Không có thao tác để hoàn tác` |
| `redo(draft)` | `draft`: Draft | Khôi phục thao tác vừa hoàn tác, trả về cặp `(loại thao tác, từ)`; in `Đã làm lại (...)` | Hết lịch sử làm lại: `Lỗi: Không có thao tác để làm lại` |
| Menu chức năng 1–6 | Lựa chọn: chuỗi | Thực hiện xem, gõ, xóa, hoàn tác, làm lại hoặc thoát chương trình | Nhập sai tùy chọn: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo đối tượng `Draft`, lần lượt thực hiện gõ ba từ `Chào`, `anh`, `Hùng` để thiết lập câu ban đầu `Chào anh Hùng`.
2. Vòng lặp hiển thị bảng menu và chờ người dùng nhập số lựa chọn từ 1 đến 6.
3. Nếu người dùng chọn 1, chương trình in ra toàn bộ nội dung tin nhắn hiện tại.
4. Nếu người dùng chọn 2, hệ thống nhận chuỗi từ mới, kiểm tra tính hợp lệ, nối vào cuối văn bản, đồng thời đẩy sự kiện `("gõ", từ)` vào ngăn xếp hoàn tác và làm sạch ngăn xếp làm lại.
5. Nếu người dùng chọn 3, hệ thống gỡ bỏ từ cuối cùng, đẩy sự kiện `("xóa", từ)` vào ngăn xếp hoàn tác và làm sạch ngăn xếp làm lại.
6. Nếu người dùng chọn 4, trích xuất thao tác đỉnh ngăn xếp hoàn tác. Nếu là `gõ` thì cắt bỏ từ cuối; nếu là `xóa` thì bổ sung lại từ đó. Chuyển thao tác này sang ngăn xếp làm lại.
7. Nếu người dùng chọn 5, lấy thao tác từ đỉnh ngăn xếp làm lại, thi hành lại thao tác tương ứng và đẩy trả về ngăn xếp hoàn tác.
8. Nếu người dùng chọn 6, xuất câu thông báo kết thúc ứng dụng và thoát vòng lặp. Nếu có lỗi dữ liệu hoặc lệnh, hệ thống in lỗi và quay lại menu chính.

## 3. Hai ngăn xếp sau từng thao tác

Các phần tử cấu thành trong hai ngăn xếp được biểu diễn theo chiều từ đáy lên đỉnh. Ba từ khởi tạo `Chào`, `anh`, `Hùng` nằm sẵn trong ngăn xếp hoàn tác từ bước thiết lập ban đầu.

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy → đỉnh) | Ngăn xếp làm lại (đáy → đỉnh) |
|---|---|---|---|
| Khởi tạo: gõ Chào, anh, Hùng | `Chào anh Hùng` | `[(gõ, Chào), (gõ, anh), (gõ, Hùng)]` | `[]` |
| Xem tin nhắn | `Chào anh Hùng` | `[(gõ, Chào), (gõ, anh), (gõ, Hùng)]` | `[]` |
| Xóa từ cuối Hùng | `Chào anh` | `[(gõ, Chào), (gõ, anh), (gõ, Hùng), (xóa, Hùng)]` | `[]` |
| Gõ từ Lan | `Chào anh Lan` | `[(gõ, Chào), (gõ, anh), (gõ, Hùng), (xóa, Hùng), (gõ, Lan)]` | `[]` |
| Hoàn tác thao tác gõ Lan | `Chào anh` | `[(gõ, Chào), (gõ, anh), (gõ, Hùng), (xóa, Hùng)]` | `[(gõ, Lan)]` |

## 4. Đỉnh ở cuối hay ở đầu list

Thiết kế đặt đỉnh ngăn xếp ở vị trí cuối của danh sách vì các phương thức `append()` và `pop()` đều thực hiện ở cuối với độ phức tạp thời gian trung bình O(1). Thao tác `peek()` thông qua chỉ số `_items[-1]` cũng đạt hiệu năng O(1).

Ngược lại, giả sử đặt đỉnh ở đầu danh sách, hàm `push()` phải dùng `insert(0, value)` và `pop()` phải dùng `pop(0)`. Cả hai phương thức này đều có độ phức tạp O(n) do yêu cầu dịch chuyển toàn bộ các phần tử còn lại trong bộ nhớ.

| Vị trí đỉnh | `push` | `pop` | Lý do |
|---|---|---|---|
| Cuối list | O(1) trung bình | O(1) | Bổ sung hoặc lấy phần tử ở đuôi mảng, không cần dịch dời các phần tử khác |
| Đầu list | O(n) | O(n) | Thao tác tại đầu mảng buộc các phần tử phía sau phải thay đổi vị trí |
