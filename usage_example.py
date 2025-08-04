from RPA.Excel.Files import Files as Excel
from excel_reader import ExcelVerticalHeaderReader

def simple_usage_example():
    """
    Ví dụ đơn giản cách sử dụng đọc file Excel với header dọc
    """
    # Khởi tạo reader
    reader = ExcelVerticalHeaderReader()
    
    # Cách 1: Đọc file Excel với header dọc
    print("=== CÁCH 1: Đọc file Excel với header dọc ===")
    data = reader.read_excel_with_vertical_headers(
        file_path="sample_vertical_headers.xlsx",
        header_column=0,        # Cột A chứa headers  
        data_start_column=1     # Dữ liệu bắt đầu từ cột B
    )
    
    for i, record in enumerate(data, 1):
        print(f"Person {i}: {record}")
    
    print("\n" + "="*50)
    
    # Cách 2: Đọc và transpose dữ liệu
    print("=== CÁCH 2: Đọc và transpose dữ liệu ===")
    transposed_data = reader.read_excel_with_transpose(
        file_path="sample_vertical_headers.xlsx",
        has_header=False
    )
    
    for i, record in enumerate(transposed_data, 1):
        print(f"Row {i}: {record}")

def custom_usage_example():
    """
    Ví dụ tùy chỉnh với file Excel khác
    """
    # Sử dụng trực tiếp RPA.Excel.Files
    excel = Excel()
    
    try:
        # Tạo file Excel tùy chỉnh
        excel.create_workbook("custom_example.xlsx")
        
        # Dữ liệu với định dạng khác
        custom_data = [
            ["ID", "001", "002", "003", "004"],
            ["Name", "John", "Jane", "Bob", "Alice"],  
            ["Department", "IT", "HR", "Finance", "Marketing"],
            ["Salary", "5000", "4500", "5500", "4800"],
            ["Status", "Active", "Active", "Inactive", "Active"]
        ]
        
        # Ghi dữ liệu
        for row_index, row_data in enumerate(custom_data, start=1):
            for col_index, cell_value in enumerate(row_data, start=1):
                excel.set_cell_value(row_index, col_index, cell_value)
        
        excel.save_workbook()
        print("Đã tạo file custom_example.xlsx")
        
    finally:
        excel.close_workbook()
    
    # Đọc file tùy chỉnh
    reader = ExcelVerticalHeaderReader()
    custom_result = reader.read_excel_with_vertical_headers("custom_example.xlsx")
    
    print("\nDữ liệu từ file tùy chỉnh:")
    for record in custom_result:
        print(f"- {record}")

if __name__ == "__main__":
    print("DEMO: Đọc file Excel với header cột dọc\n")
    
    simple_usage_example()
    print("\n" + "="*60 + "\n")
    custom_usage_example()