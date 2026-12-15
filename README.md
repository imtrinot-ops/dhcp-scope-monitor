# DHCP Scope Monitor

Công cụ Python dùng để kiểm tra mức độ sử dụng địa chỉ IP trong các DHCP Scope thông qua file CSV DHCP Lease.

## 1. Chức năng

- Đọc danh sách DHCP Lease từ file CSV.
- Phân loại địa chỉ IP theo DHCP Scope.
- Đếm số lượng IP đã cấp phát.
- Tính tỷ lệ sử dụng của từng Scope.
- Cảnh báo khi tỷ lệ sử dụng vượt 80%.
- Bỏ qua các dòng dữ liệu không hợp lệ hoặc IP nằm ngoài các Scope đã cấu hình.

## 2. Cấu trúc dự án

```text
dhcp-scope-monitor/
├── dhcp_check.py
├── test_csv.py
├── README.md
└── .gitignore
```

## 3. Yêu cầu

- Python 3.x
- Không cần cài đặt thư viện bên ngoài.
- CSV đầu vào phải có cột `IPAddress`.

## 4. Cấu hình DHCP Scope

| Scope | Network | Capacity |
|---|---|---:|
| KeToan | 10.15.0.0/25 | 117 |
| TuVanThue | 10.15.0.128/27 | 29 |
| Server | 10.15.0.160/27 | 29 |
| HanhChinh | 10.15.0.192/28 | 13 |
| MayIn | 10.15.0.208/28 | 13 |

Các thông số Scope và capacity được khai báo trong biến `SCOPES` của `dhcp_check.py`.

## 5. Hướng dẫn chạy

### Bước 1: Tạo dữ liệu kiểm thử

```bash
python test_csv.py
```

Lệnh trên tạo file `test.csv` với dữ liệu IP mẫu.

### Bước 2: Chạy chương trình

```bash
python dhcp_check.py test.csv
```

Nếu không truyền tên file, chương trình mặc định đọc `leases.csv`:

```bash
python dhcp_check.py
```

### Bước 3: Sử dụng dữ liệu thực tế

```bash
python dhcp_check.py leases.csv
```

Đảm bảo file CSV có tiêu đề cột chính xác là `IPAddress`.

## 6. Kết quả mong đợi

```text
Scope       Da cap  Toi da   Ty le  Canh bao
KeToan         100     117   85.5%  !!! TREN 80%
TuVanThue       10      29   34.5%
Server           0      29    0.0%
HanhChinh       11      13   84.6%  !!! TREN 80%
MayIn            0      13    0.0%
```

## 7. Cơ chế cảnh báo

Chương trình cảnh báo khi:

```python
pct > 80
```

Tức là tỷ lệ sử dụng phải lớn hơn 80% mới hiển thị cảnh báo.

## 8. Lưu ý

- `test_csv.py` chỉ tạo dữ liệu mẫu, không đọc DHCP Server trực tiếp.
- `dhcp_check.py` xử lý dữ liệu CSV, không thực hiện truy vấn mạng.
- Cần cập nhật `SCOPES` nếu cấu trúc mạng thay đổi.

## 9. License

MIT License (có thể bổ sung file LICENSE khi lựa chọn và xác nhận giấy phép phù hợp).
