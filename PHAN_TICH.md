# Phân tích và thiết kế: tối ưu báo cáo cuối ngày

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| daily_report_fast | list các dict gồm code, buyer, amount | dict gồm 5 khóa total, buyers, best_buyer, big_orders, largest giống daily_report | Rỗng trả về dict các giá trị rỗng |

## 2. Các phần của bản đang chạy

| Phần | Số bước theo n, k | Big-O | Cách viết lại | Big-O sau khi viết lại |
|---|---|---|---|---|
| Tổng tiền | n | O(n) | Cộng một lượt bằng sum | O(n) |
| Đếm khách | n * k | O(n * k) | Sắp xếp danh sách cặp (buyer, i, amount) rồi gom nhóm vào totals, lấy len(totals) | O(n log n) |
| Khách chi nhiều nhất | k * n | O(n * k) | Cộng dồn từng nhóm trong totals cùng -i, lấy max(totals) | O(n log n) |
| Đơn lớn | n mũ 2 | O(n mũ 2) | Tính average một lần ngoài vòng lặp rồi lọc | O(n) |
| Đơn cao nhất | n log n | O(n log n) | Tìm trực tiếp bằng max(orders, key=...) | O(n) |

Phần làm báo cáo chạy cả đêm: Do logic chủ yếu là O(n mũ 2)

## 3. Đo bản đang chạy bằng timeit

| n | Thời gian (giây) | Tỉ lệ so với lần trước |
|---|---|---|
| 1.000 | 0.0489 | - |
| 2.000 | 0.1887 | 3.86 |
| 4.000 | 0.7711 | 4.09 |

Phiên bản Python và máy đo: Python 3.15.2, MSI GF65

## 4. Giữ đúng bẫy 1 và bẫy 2

- Bẫy 1 (hai khách chi bằng nhau): Mỗi nhóm khách trong totals lưu [tổng_tiền, -i, tên_khách] với i là vị trí xuất hiện đầu tiên trong orders. Khi gọi max(totals), nếu tổng tiền bằng nhau thì Python so tiếp -i; khách đứng trước có i nhỏ hơn nên -i lớn hơn và được chọn.
- Bẫy 2 (hai đơn cùng giá trị cao nhất): Dùng max(orders, key=lambda o: o[amount]) nên chỉ cập nhật khi gặp giá trị lớn hơn hẳn, đơn đứng trước được giữ lại.

## 5. Độ phức tạp cả báo cáo

| | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản đang chạy | O(n mũ 2) | O(k + n) |
| Bản mới | O(n log n) | O(n) |

## Nghiên cứu mở rộng

cProfile: các cột và cách đọc:

- ncalls: số lần hàm được gọi
- tottime: thời gian chạy riêng trong hàm đó, không tính hàm con
- percall (cột 1): trung bình tottime cho mỗi lần gọi
- cumtime: tổng thời gian của hàm đó cộng với các hàm con bên trong
- percall (cột 2): trung bình cumtime cho mỗi lần gọi
- filename:lineno(function): tên tệp, dòng code và tên hàm

5 dòng đầu của bảng cProfile:

```plaintext
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      4/1    0.000    0.000    2.351    2.351 {built-in method builtins.exec}
        1    0.000    0.000    2.351    2.351 nghien_cuu.py:1(<module>)
        1    0.003    0.003    2.343    2.343 nghien_cuu.py:5(main)
        1    0.084    0.084    2.330    2.330 bao_cao_ngay.py:4(daily_report)
     3000    1.189    0.000    2.244    0.001 {built-in method builtins.sum}
```

Có khớp với phân tích ở mục 2 không: Có, do hàm sum O(n mũ 2) chiếm gần hết thời gian.

Nguồn đã đọc:

1. Google AI để tìm nhanh kiến thức về tuple, logic chạy hàm.
