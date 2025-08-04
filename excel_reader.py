from RPA.Excel.Files import Files as Excel
import pandas as pd
from typing import List, Dict, Optional

class ExcelVerticalHeaderReader:
    def __init__(self):
        self.excel = Excel()
    
    def read_excel_with_vertical_headers(self, 
                                       file_path: str, 
                                       worksheet_name: Optional[str] = None,
                                       header_column: int = 0,
                                       data_start_column: int = 1) -> List[Dict]:
        """
        Đọc file Excel với header cột dọc (vertical headers)
        
        Args:
            file_path: Đường dẫn đến file Excel
            worksheet_name: Tên worksheet (nếu không chỉ định sẽ dùng sheet đầu tiên)
            header_column: Cột chứa headers (mặc định là cột 0 - cột A)
            data_start_column: Cột bắt đầu chứa dữ liệu (mặc định là cột 1 - cột B)
        
        Returns:
            List[Dict]: Danh sách các dictionary chứa dữ liệu
        """
        try:
            # Mở file Excel
            self.excel.open_workbook(file_path)
            
            # Chọn worksheet
            if worksheet_name:
                self.excel.set_active_worksheet(worksheet_name)
            
            # Đọc tất cả dữ liệu từ worksheet
            worksheet_data = self.excel.read_worksheet_as_table(header=False)
            
            # Chuyển đổi thành DataFrame để dễ xử lý
            df = pd.DataFrame(worksheet_data)
            
            # Lấy headers từ cột đầu tiên (hoặc cột được chỉ định)
            headers = df.iloc[:, header_column].dropna().tolist()
            
            # Lấy dữ liệu từ các cột còn lại
            data_columns = df.iloc[:, data_start_column:]
            
            # Tạo list of dictionaries
            result = []
            
            # Duyệt qua từng cột dữ liệu
            for col_index in range(data_columns.shape[1]):
                record = {}
                data_values = data_columns.iloc[:, col_index].tolist()
                
                # Kết hợp headers với values
                for i, header in enumerate(headers):
                    if i < len(data_values):
                        record[str(header)] = data_values[i] if pd.notna(data_values[i]) else ""
                    else:
                        record[str(header)] = ""
                
                # Chỉ thêm record nếu có ít nhất một giá trị không rỗng
                if any(str(value).strip() for value in record.values() if value):
                    result.append(record)
            
            return result
            
        except Exception as e:
            print(f"Lỗi khi đọc file Excel: {str(e)}")
            return []
        finally:
            # Đóng file Excel
            try:
                self.excel.close_workbook()
            except:
                pass
    
    def read_excel_with_transpose(self, 
                                file_path: str, 
                                worksheet_name: Optional[str] = None,
                                has_header: bool = True) -> List[Dict]:
        """
        Đọc file Excel và transpose dữ liệu (chuyển hàng thành cột)
        
        Args:
            file_path: Đường dẫn đến file Excel
            worksheet_name: Tên worksheet
            has_header: Có header hay không
        
        Returns:
            List[Dict]: Danh sách các dictionary chứa dữ liệu đã transpose
        """
        try:
            # Mở file Excel
            self.excel.open_workbook(file_path)
            
            # Chọn worksheet
            if worksheet_name:
                self.excel.set_active_worksheet(worksheet_name)
            
            # Đọc dữ liệu
            worksheet_data = self.excel.read_worksheet_as_table(header=has_header)
            
            # Chuyển đổi thành DataFrame
            df = pd.DataFrame(worksheet_data)
            
            # Transpose DataFrame
            df_transposed = df.T
            
            # Nếu có header, sử dụng hàng đầu tiên làm column names
            if has_header and len(df_transposed) > 0:
                df_transposed.columns = df_transposed.iloc[0]
                df_transposed = df_transposed.drop(df_transposed.index[0])
            
            # Chuyển về list of dictionaries
            result = df_transposed.to_dict('records')
            
            return result
            
        except Exception as e:
            print(f"Lỗi khi đọc và transpose file Excel: {str(e)}")
            return []
        finally:
            try:
                self.excel.close_workbook()
            except:
                pass

    def create_sample_excel_vertical_headers(self, output_path: str = "sample_vertical_headers.xlsx"):
        """
        Tạo file Excel mẫu với header cột dọc để test
        """
        try:
            # Tạo workbook mới
            self.excel.create_workbook(output_path)
            
            # Dữ liệu mẫu với header dọc
            sample_data = [
                ["Tên", "Nguyễn Văn A", "Trần Thị B", "Lê Văn C"],
                ["Tuổi", "25", "30", "28"],
                ["Địa chỉ", "Hà Nội", "HCM", "Đà Nẵng"],
                ["Email", "a@email.com", "b@email.com", "c@email.com"],
                ["Số điện thoại", "0123456789", "0987654321", "0111222333"],
                ["Phòng ban", "IT", "Marketing", "Sales"]
            ]
            
            # Ghi dữ liệu vào worksheet
            for row_index, row_data in enumerate(sample_data, start=1):
                for col_index, cell_value in enumerate(row_data, start=1):
                    self.excel.set_cell_value(row_index, col_index, cell_value)
            
            # Lưu file
            self.excel.save_workbook()
            print(f"Đã tạo file mẫu: {output_path}")
            
        except Exception as e:
            print(f"Lỗi khi tạo file mẫu: {str(e)}")
        finally:
            try:
                self.excel.close_workbook()
            except:
                pass


# Ví dụ sử dụng
def main():
    reader = ExcelVerticalHeaderReader()
    
    # Tạo file mẫu để test
    print("1. Tạo file Excel mẫu với header dọc...")
    reader.create_sample_excel_vertical_headers()
    
    # Đọc file với header dọc
    print("\n2. Đọc file Excel với header dọc...")
    data = reader.read_excel_with_vertical_headers("sample_vertical_headers.xlsx")
    
    if data:
        print("Dữ liệu đọc được:")
        for i, record in enumerate(data, 1):
            print(f"\nBản ghi {i}:")
            for key, value in record.items():
                print(f"  {key}: {value}")
    else:
        print("Không có dữ liệu hoặc có lỗi xảy ra")
    
    # Đọc file với phương pháp transpose
    print("\n3. Đọc file Excel với phương pháp transpose...")
    transposed_data = reader.read_excel_with_transpose("sample_vertical_headers.xlsx", has_header=False)
    
    if transposed_data:
        print("Dữ liệu transpose:")
        for i, record in enumerate(transposed_data, 1):
            print(f"\nBản ghi {i}:")
            for key, value in record.items():
                print(f"  Cột {key}: {value}")


if __name__ == "__main__":
    main()