# Đọc File Excel với Header Cột Dọc (Vertical Headers)

Thư viện này giúp bạn đọc file Excel có cấu trúc header dọc (vertical headers) bằng RPA.Excel.Files.

## Cài đặt

```bash
pip install rpaframework pandas
```

## Cấu trúc Excel với Header Dọc

File Excel với header dọc có dạng:

```
| Tên           | Nguyễn Văn A | Trần Thị B   | Lê Văn C     |
| Tuổi          | 25           | 30           | 28           |
| Địa chỉ       | Hà Nội       | HCM          | Đà Nẵng      |
| Email         | a@email.com  | b@email.com  | c@email.com  |
| Số điện thoại | 0123456789   | 0987654321   | 0111222333   |
| Phòng ban     | IT           | Marketing    | Sales        |
```

## Sử dụng

### 1. Import và khởi tạo

```python
from RPA.Excel.Files import Files as Excel
from excel_reader import ExcelVerticalHeaderReader

reader = ExcelVerticalHeaderReader()
```

### 2. Đọc file Excel với header dọc

```python
data = reader.read_excel_with_vertical_headers(
    file_path="file.xlsx",
    header_column=0,        # Cột chứa headers (mặc định cột A = 0)
    data_start_column=1     # Cột bắt đầu dữ liệu (mặc định cột B = 1)
)

# Kết quả:
# [
#   {'Tên': 'Nguyễn Văn A', 'Tuổi': '25', 'Địa chỉ': 'Hà Nội', ...},
#   {'Tên': 'Trần Thị B', 'Tuổi': '30', 'Địa chỉ': 'HCM', ...},
#   ...
# ]
```

### 3. Đọc và transpose dữ liệu

```python
transposed_data = reader.read_excel_with_transpose(
    file_path="file.xlsx",
    has_header=False
)
```

### 4. Tạo file Excel mẫu

```python
reader.create_sample_excel_vertical_headers("sample.xlsx")
```

## Các phương thức chính

### `read_excel_with_vertical_headers()`

**Tham số:**
- `file_path`: Đường dẫn file Excel
- `worksheet_name`: Tên worksheet (tùy chọn)
- `header_column`: Cột chứa headers (mặc định 0)
- `data_start_column`: Cột bắt đầu dữ liệu (mặc định 1)

**Trả về:** `List[Dict]` - Danh sách dictionary chứa dữ liệu

### `read_excel_with_transpose()`

**Tham số:**
- `file_path`: Đường dẫn file Excel  
- `worksheet_name`: Tên worksheet (tùy chọn)
- `has_header`: Có header hay không (mặc định True)

**Trả về:** `List[Dict]` - Dữ liệu đã transpose

### `create_sample_excel_vertical_headers()`

**Tham số:**
- `output_path`: Đường dẫn file output (mặc định "sample_vertical_headers.xlsx")

Tạo file Excel mẫu để test.

## Ví dụ hoàn chỉnh

```python
from excel_reader import ExcelVerticalHeaderReader

# Khởi tạo
reader = ExcelVerticalHeaderReader()

# Tạo file mẫu
reader.create_sample_excel_vertical_headers("test.xlsx")

# Đọc dữ liệu
data = reader.read_excel_with_vertical_headers("test.xlsx")

# In kết quả
for i, record in enumerate(data, 1):
    print(f"Bản ghi {i}:")
    for key, value in record.items():
        print(f"  {key}: {value}")
    print()
```

## Lưu ý

1. File Excel phải có cấu trúc header dọc (cột đầu chứa tên trường)
2. Dữ liệu bắt đầu từ cột thứ 2 trở đi
3. Các cell trống sẽ được chuyển thành chuỗi rỗng ""
4. Chỉ các record có ít nhất một giá trị không rỗng mới được thêm vào kết quả

## Xử lý lỗi

- Nếu file không tồn tại hoặc có lỗi, phương thức sẽ trả về list rỗng `[]`
- Lỗi sẽ được in ra console để debug