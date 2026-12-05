# Phân tích và thiết kế: tối ưu thưởng chuỗi ngày mua hàng

## 1. Input / Output

| Hàm / chức năng  | Đầu vào (kiểu dữ liệu)                                         | Trả về khi hợp lệ                                                           | Trả về trong các bẫy                                                                                                                                        |
| ---------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `make_days`      | Không có                                                       | Bản sao lịch sử mẫu gồm 9 số thứ tự ngày                                    | Không làm thay đổi `SAMPLE_DAYS` khi chỉnh sửa lịch sử nhận được                                                                                            |
| `make_big_days`  | `n` (`int`): số ngày cần tạo                                   | Danh sách `n` số thứ tự ngày tăng dần, có ngắt quãng                        | Với `n = 100.000`, tạo được lịch sử lớn để kiểm tra tốc độ                                                                                                  |
| `to_text`        | `day` (`int`): số thứ tự ngày                                  | Chuỗi ngày theo dạng `YYYY-MM-DD`                                           | Không sử dụng chuỗi ngày tự định dạng khác                                                                                                                  |
| `_streak_end`    | `days` (`list[int]`): lịch sử ngày mua                         | Số ngày liên tiếp tính từ ngày cuối cùng trở về trước                       | Lịch sử rỗng trả `0`; một ngày trả `1`                                                                                                                      |
| `report_slow`    | `days` (`list[int]`)                                           | Bộ `(chuỗi dài nhất, chuỗi hiện tại, tổng điểm)`                            | Lịch sử rỗng trả `(0, 0, 0)`; độ dài lớn có thể gặp `RecursionError`                                                                                        |
| `report_fast`    | `days` (`list[int]`)                                           | Cùng bộ kết quả với `report_slow`                                           | Lịch sử rỗng trả `(0, 0, 0)`; 10 ngày liên tiếp có tổng 49 điểm; 100.000 ngày vẫn xử lý được                                                                |
| `add_day`        | `days` (`list[int]`), `text` (`str`)                           | Thêm ngày hợp lệ vào cuối lịch sử và trả về số thứ tự ngày vừa thêm         | Sai định dạng: `Ngày phải có dạng YYYY-MM-DD`; ngày mới không lớn hơn ngày cuối: `Ngày mua phải sau ngày mua gần nhất (<ngày>)`; lịch sử giữ nguyên khi lỗi |
| `benchmark`      | `sizes` (danh sách hoặc tuple số lượng ngày), `number` (`int`) | Danh sách bộ `(n, thời gian bản cũ, thời gian bản mới)` tính bằng mili giây | Dùng các mốc 200, 400, 800; số đo có thể thay đổi theo máy và phiên bản Python                                                                              |
| `slow_fails`     | `n` (`int`): số ngày kiểm tra                                  | `True` nếu bản cũ gặp `RecursionError`, ngược lại `False`                   | Với 3.000 ngày, bản cũ phải gặp `RecursionError` trong cấu hình Python mặc định                                                                             |
| Menu chức năng 1 | Số ngày cần xem (`int`)                                        | In tối đa `k` ngày mua mới nhất, ngày mới nhất đứng trước                   | `0`, số âm hoặc dữ liệu không phải số nguyên: `Lỗi: Số ngày phải là số nguyên dương`                                                                        |
| Menu chức năng 2 | Ngày mua (`str`, dạng `YYYY-MM-DD`)                            | Ghi ngày mới và in chuỗi hiện tại                                           | Sai định dạng hoặc ngày không sau ngày gần nhất: in thông báo lỗi tương ứng, không thêm dữ liệu                                                             |
| Menu chức năng 3 | Lịch sử ngày mua hiện tại                                      | In chuỗi dài nhất, chuỗi hiện tại và tổng điểm                              | Lịch sử rỗng vẫn có báo cáo `(0, 0, 0)`                                                                                                                     |
| Menu chức năng 4 | Không có                                                       | In bảng benchmark với 200, 400, 800 ngày và kiểm tra bản cũ với 3.000 ngày  | Bản cũ được thông báo gặp `RecursionError`                                                                                                                  |
| Menu chức năng 5 | Không có                                                       | In lời chào kết thúc và dừng chương trình                                   | Lựa chọn ngoài 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`                                                                                   |

**Quy ước dữ liệu:** lịch sử lưu số thứ tự ngày (`date.toordinal()`), tăng dần và không trùng. Hai ngày tạo thành chuỗi liên tiếp khi số thứ tự ngày sau bằng số thứ tự ngày trước cộng 1. Điểm của một ngày bằng độ dài chuỗi tính đến ngày đó, nhưng không vượt quá 7.

**Lưu ý khi hoàn thiện mã:** `report_slow` được giữ nguyên theo đề nhưng có gọi `_streak_end(days)`. Tệp khởi đầu chưa có phần định nghĩa `_streak_end`, vì vậy hàm phụ này được bổ sung riêng để bản cũ có thể chạy và dùng làm căn cứ đối chiếu.

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm                                                               | Cơ sở                                                                         | Phần ghép                                                                                                  | Tiến về cơ sở                                        | Độ sâu lớn nhất                                                      |
| ----------------------------------------------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- | -------------------------------------------------------------------- |
| `report_slow(days)`                                               | `days` rỗng, trả `(0, 0, 0)`                                                  | Nhận kết quả của phần lịch sử ngắn hơn, tính chuỗi kết thúc hiện tại, cập nhật chuỗi dài nhất và cộng điểm | Gọi `report_slow(days[:-1])`, mỗi lần giảm 1 phần tử | Tăng theo số ngày; cần khoảng `n + 1` lần gọi kể cả trường hợp cơ sở |
| `_streak_end(days)`                                               | Danh sách rỗng thì trả `0`; hoặc không còn ngày liên tiếp ở phía trước        | Tăng biến đếm khi ngày hiện tại liên tiếp với ngày đứng trước                                              | Chỉ số giảm dần về đầu danh sách                     | Không dùng đệ quy; call stack không tăng theo số ngày                |
| `report_fast(days)`                                               | Hết lượt duyệt thì trả kết quả; danh sách rỗng giữ các giá trị ban đầu bằng 0 | Cập nhật chuỗi hiện tại, chuỗi dài nhất và tổng điểm ngay trong mỗi lượt                                   | Chỉ số vòng lặp tăng từ đầu đến cuối danh sách       | Không dùng đệ quy; call stack không tăng theo số ngày                |
| `current_streak_tail(days, index, current)` trong `nghien_cuu.py` | `index == len(days)`, trả biến tích lũy `current`                             | Tính `next_current` dựa trên ngày đang xét                                                                 | Gọi lại hàm với `index + 1` và giá trị tích lũy mới  | Tăng theo số ngày; CPython vẫn tạo frame cho từng lời gọi            |

### Luồng xử lý của `report_fast`

1. Khởi tạo `longest = 0`, `current = 0`, `points = 0`.
2. Duyệt từng vị trí trong `days` từ đầu đến cuối.
3. Nếu đang ở phần tử đầu tiên hoặc ngày hiện tại không liền sau ngày trước đó, đặt `current = 1`; ngược lại tăng `current` thêm 1.
4. Nếu `current` lớn hơn `longest`, cập nhật `longest`.
5. Cộng `min(current, 7)` vào `points` để giới hạn điểm của mỗi ngày ở mức 7.
6. Kết thúc vòng lặp và trả `(longest, current, points)`.

### Luồng xử lý của chương trình menu

1. Tạo lịch sử ban đầu bằng `make_days()`.
2. Hiển thị menu và đọc lựa chọn.
3. Với lựa chọn 1, kiểm tra số nguyên dương rồi lấy các ngày cuối danh sách theo thứ tự đảo ngược.
4. Với lựa chọn 2, gọi `add_day`; nếu hợp lệ thì gọi `report_fast` để lấy chuỗi hiện tại.
5. Với lựa chọn 3, gọi `report_fast` và in báo cáo.
6. Với lựa chọn 4, gọi `benchmark((200, 400, 800))`, sau đó gọi `slow_fails(3000)`.
7. Với lựa chọn 5, in lời chào và kết thúc. Lựa chọn không hợp lệ chỉ in thông báo lỗi rồi quay lại menu.

## 3. Đệ quy hay vòng lặp cho báo cáo chuỗi; giới hạn 100.000 ngày

`report_slow` phù hợp để minh họa cách một bài toán được chia thành các bài toán nhỏ hơn: mỗi lần bỏ ngày cuối, giải quyết lịch sử ngắn hơn rồi ghép kết quả. Tuy nhiên, cách làm này không phù hợp với lịch sử dài vì mỗi lần gọi đều tạo một list mới bằng `days[:-1]`, đồng thời giữ nhiều lời gọi hàm đang chờ trả kết quả.

`report_fast` sử dụng vòng lặp vì dữ liệu có thể lên đến 100.000 ngày. Ba biến `longest`, `current`, `points` đủ để lưu trạng thái cần thiết; không cần tạo list con, không cần lưu kết quả trung gian của từng lần gọi và không phụ thuộc giới hạn đệ quy. Thuật toán duyệt mỗi phần tử đúng một lần.

Kết quả kiểm tra với `make_big_days(100000)`:

- Chuỗi dài nhất: 9 ngày.
- Tổng điểm: 466.663.
- Thời gian đo một lượt trong môi trường thực hiện kiểm tra: khoảng 61,46 ms, nhỏ hơn giới hạn 1 giây.

## 4. Chạy tay bẫy 2 — trần 7 điểm

Lịch sử gồm 10 ngày liên tiếp, ví dụ các số thứ tự ngày từ 100 đến 109. Chuỗi tăng liên tục nên độ dài chuỗi hiện tại tăng từ 1 đến 10. Điểm từng ngày chỉ tăng đến 7, sau đó giữ nguyên 7.

| Ngày trong chuỗi | Độ dài chuỗi tính đến ngày đó | Điểm ngày đó | Tổng điểm sau ngày đó |
| ---------------: | ----------------------------: | -----------: | --------------------: |
|                1 |                             1 |            1 |                     1 |
|                2 |                             2 |            2 |                     3 |
|                3 |                             3 |            3 |                     6 |
|                4 |                             4 |            4 |                    10 |
|                5 |                             5 |            5 |                    15 |
|                6 |                             6 |            6 |                    21 |
|                7 |                             7 |            7 |                    28 |
|                8 |                             8 |            7 |                    35 |
|                9 |                             9 |            7 |                    42 |
|               10 |                            10 |            7 |                    49 |

Kết quả cuối cùng là `(10, 10, 49)`. Nếu cộng trực tiếp độ dài chuỗi từ ngày thứ 8 trở đi mà không dùng `min(current, 7)`, tổng điểm sẽ bị tính sai.

### Đối chiếu dữ liệu mẫu

Các ngày mẫu tạo thành ba chuỗi: ngày 1–3, ngày 5–6 và ngày 10–13. Điểm tương ứng là `1 + 2 + 3 + 1 + 2 + 1 + 2 + 3 + 4 = 19`. Chuỗi dài nhất và chuỗi hiện tại đều dài 4 ngày, do đó kết quả là `(4, 4, 19)`.

## 5. Độ phức tạp

Gọi `n` là số ngày trong lịch sử; `k` là độ dài chuỗi liên tiếp kết thúc tại ngày cuối.

| Hàm                | Thời gian                                                                                                                        | Bộ nhớ phụ                                                                                                   |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| `make_days`        | `O(1)` với dữ liệu mẫu cố định 9 ngày                                                                                            | `O(1)` với kích thước mẫu cố định                                                                            |
| `make_big_days(n)` | `O(n)`                                                                                                                           | `O(n)` để tạo danh sách                                                                                      |
| `to_text`          | `O(1)`                                                                                                                           | `O(1)`                                                                                                       |
| `_streak_end`      | `O(k)`, trường hợp xấu nhất `O(n)`                                                                                               | `O(1)`                                                                                                       |
| `report_slow`      | `O(n²)` trong trường hợp xấu nhất do cắt list ở từng tầng và tính lại chuỗi kết thúc                                             | `O(n²)` bộ nhớ đỉnh do các list con còn được giữ trong các lời gọi đang chờ; riêng số frame đệ quy là `O(n)` |
| `report_fast`      | `O(n)`, duyệt danh sách một lần                                                                                                  | `O(1)`, chỉ dùng một số biến đếm                                                                             |
| `add_day`          | `O(1)` cho kiểm tra ngày và thêm cuối list (thao tác append có chi phí trung bình `O(1)`)                                        | `O(1)` ngoài phần lịch sử                                                                                    |
| `benchmark`        | Với mỗi kích thước `n`, thời gian đo phụ thuộc chủ yếu vào `report_slow` là `O(n²)` và `report_fast` là `O(n)`; lặp `number` lần | `O(n)` cho danh sách giả lập lớn nhất                                                                        |
| `slow_fails(n)`    | Tăng theo số tầng đệ quy trước khi trả về hoặc gặp lỗi; với `n` vượt giới hạn, chỉ đi đến độ sâu tối đa cho phép                 | Các list lát cắt được giữ trong lời gọi lồng nhau, có thể tăng theo bình phương số tầng đã đi qua            |

Nguyên nhân chính khiến `report_slow` chậm không chỉ nằm ở việc gọi hàm nhiều lần. Biểu thức `days[:-1]` tạo list mới và sao chép các phần tử. Với danh sách ban đầu có `n` phần tử, số phần tử phải sao chép qua các tầng xấp xỉ `(n - 1) + (n - 2) + ... + 1`, tương đương `n(n - 1) / 2`, tức `O(n²)`. Các list con còn tồn tại khi lời gọi cha đang chờ lời gọi con trả kết quả, làm bộ nhớ đỉnh tăng mạnh.

### Bảng đo chức năng 4

Đo bằng `timeit` với `number = 3`; thời gian trong bảng là trung bình một lượt chạy. Kết quả ghi nhận khi chạy menu trên môi trường Python 3.13.5:

| Số ngày (`n`) | Bản cũ (ms) | Bản mới (ms) |
| ------------: | ----------: | -----------: |
|           200 |        0,58 |        0,033 |
|           400 |        1,80 |        0,065 |
|           800 |        5,50 |        0,155 |

Bản cũ tăng thời gian nhanh hơn khi số ngày tăng do việc cắt list lặp lại và đệ quy lồng nhau. Bản mới tăng gần tuyến tính theo số ngày vì mỗi phần tử chỉ được duyệt một lần. Số đo phụ thuộc cấu hình máy, phiên bản Python và tải hệ thống; khi chạy trên máy khác, cần chạy lại chức năng 4 và cập nhật bảng theo kết quả thực tế.

## Nghiên cứu mở rộng

### Đệ quy đuôi

Đệ quy đuôi là trường hợp lời gọi đệ quy nằm ở vị trí cuối cùng của hàm. Sau khi lời gọi đó trả kết quả, hàm hiện tại không còn phép tính nào cần thực hiện. Một biến tích lũy thường được truyền qua tham số để giữ kết quả trung gian.

Trong `nghien_cuu.py`, `current_streak_tail` dùng `current` làm tham số tích lũy và gọi lại chính nó với `index + 1`. Cấu trúc lời gọi là đệ quy đuôi, nhưng điều đó không tự động làm giảm số frame trong CPython.

### Vì sao CPython không tối ưu đệ quy đuôi

CPython hiện không thực hiện tail-call optimization cho lời gọi hàm Python. Tài liệu Python 3.14 phân biệt rõ tối ưu tail-call bên trong bộ thông dịch (các hàm C triển khai opcode) với tối ưu lời gọi đuôi của hàm Python; hai cơ chế này không giống nhau. Một lý do thiết kế được Guido van Rossum giải thích là việc loại bỏ frame có thể làm mất thông tin trong traceback và khiến quá trình gỡ lỗi khó hơn.

Vì vậy, dù `current_streak_tail` viết lời gọi đệ quy ở dòng cuối cùng, mỗi lần gọi vẫn chiếm thêm một mức đệ quy. Khi chạy với 5.000 ngày trong môi trường có giới hạn đệ quy mặc định 1.000, hàm vẫn gặp `RecursionError`. Ngược lại, `report_fast` dùng vòng lặp nên xử lý được cùng dữ liệu mà không tăng call stack theo số ngày.

### Giới hạn đệ quy và rủi ro khi tăng giới hạn

`sys.getrecursionlimit()` dùng để xem giới hạn hiện tại. `sys.setrecursionlimit()` có thể thay đổi giới hạn, nhưng không phải cách sửa phù hợp cho thuật toán này:

- Tăng giới hạn không loại bỏ số lượng lời gọi đệ quy; nó chỉ cho phép chương trình đi sâu hơn.
- Mỗi lời gọi vẫn cần tài nguyên cho frame và trạng thái thực thi.
- Giới hạn an toàn phụ thuộc nền tảng. Tài liệu Python cảnh báo giới hạn quá cao có thể làm tràn stack C và khiến tiến trình Python bị crash.
- Tăng giới hạn không xử lý được chi phí cắt list `O(n²)` của `report_slow`.

Kết quả thử nghiệm trong môi trường tạo bài:

| Nội dung                     | Kết quả                                  |
| ---------------------------- | ---------------------------------------- |
| Phiên bản Python             | Python 3.13.5                            |
| `sys.getrecursionlimit()`    | 1.000                                    |
| Đệ quy đuôi với 5.000 ngày   | Gặp `RecursionError`                     |
| `report_fast` với 5.000 ngày | Chạy thành công, kết quả `(9, 5, 23325)` |

### Nguồn đã đọc

1. Python Documentation — `sys.getrecursionlimit()` và `sys.setrecursionlimit()`: https://docs.python.org/3/library/sys.html#sys.getrecursionlimit và https://docs.python.org/3/library/sys.html#sys.setrecursionlimit
2. Python Documentation — What's New in Python 3.14, phân biệt tail-call interpreter với tail-call optimization của hàm Python: https://docs.python.org/3/whatsnew/3.14.html
3. Guido van Rossum — _Tail Recursion Elimination_, giải thích quan điểm thiết kế và ảnh hưởng đến traceback: https://neopythonic.blogspot.com/2009/04/tail-recursion-elimination.html
