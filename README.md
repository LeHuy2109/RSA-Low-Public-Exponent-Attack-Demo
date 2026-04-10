# RSA Low Public Exponent Attack Demo

Dự án này mô phỏng kỹ thuật thám mã lựa chọn bản mã dựa trên lỗ hổng **Số mũ công khai nhỏ** trong hệ mật RSA.

## 1. Giới thiệu kỹ thuật

Kỹ thuật này lợi dụng việc kẻ tấn công bắt được nhiều bản mã của cùng một thông điệp $M$ gửi cho các người nhận khác nhau.

## 2. Kiến trúc các File

Dự án được chia thành 3 thực thể độc lập để mô phỏng thực tế:

*   **`client.py`**: Mô phỏng hạ tầng khóa. File này có nhiệm vụ tạo ra các module $n$ ($n = p \times q$) và lưu trữ khóa công khai của người nhận vào `list_key.txt`.
*   **`alice.py`**: Đóng vai trò người gửi tin. Alice đọc danh sách khóa công khai, mã hóa thông điệp $M$ thành các bản mã $C_i = M^e \pmod{n_i}$ và phát tán chúng.
*   **`eve.py`**: Đóng vai trò kẻ nghe trộm (Eavesdropper). Eve bắt được các cặp $(C, n)$ trong file `capture.txt`, giải hệ phương trình đồng dư (CRT) và khai căn bậc $e$ để khôi phục bản rõ $M$.

## 3. Hướng dẫn sử dụng

### Quy trình thực hiện

*   **Bước 1 - Khởi tạo khóa**: Chạy `python client.py`. Các module $n$ sẽ được tạo và lưu vào `list_key.txt`.
*   **Bước 2 - Phát tin**: Chạy `python alice.py`. Thông điệp $M$ sẽ được mã hóa và tạo ra file dữ liệu "bắt được" `capture.txt`.
*   **Bước 3 - Tấn công**: Chạy `python eve.py`. Nhập số mũ $e$ nghi ngờ để bắt đầu thám mã.

### Cấu hình

*   Thay đổi số lượng người nhận, số mũ công khai $e$, độ dài khóa (bit) trong `client.py`.
*   Thay đổi nội dung thông điệp và số lượng bản mã phát đi trong `alice.py`.

## 4. Lưu ý quan trọng

Để cuộc tấn công thành công, điều kiện tiên quyết là số lượng bản mã bắt được ($k$) phải lớn hơn hoặc bằng giá trị số mũ công khai ($e$):

$$k \ge e$$

Nếu $k < e$, tích của các module $n$ sẽ nhỏ hơn $M^e$, khiến kết quả thu được từ Định lý số dư Trung Hoa bị sai lệch do phép toán modulo.

Vẫn có các trường hợp $k < e$ mà vẫn có thể tấn công thành công, đó là khi $M^e < \prod_{i=1}^{k} n_i$.

## 5. Kết quả đạt được

Khi thực hiện đúng quy trình, Eve có thể:

1.  Khôi phục hoàn toàn bản rõ $M$ dưới dạng số và văn bản (ASCII) mà không cần bất kỳ khóa bí mật nào.
2.  Xem được thông tin về thời gian giải mã (thường tính bằng mili giây), minh chứng cho sức mạnh của thuật toán toán học so với tấn công vét cạn thông thường.
