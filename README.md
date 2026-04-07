# Lab 4: Xây dựng AI Agent (TravelBuddy)

## Thông tin sinh viên
- **Họ và tên:** Lưu Linh Ly
- **Mã học viên (MSSV):** 2A202600119
- **Lớp:** E403

## Mô tả project
Dự án này là bài Lab 4: Xây dựng AI Agent với LangGraph. Trợ lý "TravelBuddy" được thiết kế để hỗ trợ người dùng lập kế hoạch du lịch thông minh, bao gồm các chức năng:
- Tra cứu chuyến bay giữa các thành phố (hỗ trợ tìm kiếm ngược).
- Tìm kiếm và lọc khách sạn theo tiêu chí ngân sách và đánh giá.
- Tính toán chi tiết ngân sách chuyến đi.

## Cấu trúc project
- `agent.py`: Định nghĩa `StateGraph`, các nodes và logic luồng điều khiển của Agent.
- `tools.py`: Triển khai các công cụ (Custom Tools) với logic xử lý dữ liệu giả (Mock data) và xử lý ngoại lệ.
- `system_prompt.txt`: Định nghĩa Persona và bộ luật cho Agent (Prompt Engineering).
- `test_results.md`: Tổng hợp kết quả các test cases và log thực thi của Agent.
- `.env`: File cấu hình API Key (không bao gồm trong bản nộp)."# Lab4" 
