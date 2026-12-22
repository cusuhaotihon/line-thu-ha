# Cập nhật dữ liệu

Web là một tệp `index.html` tĩnh, số liệu được nhúng sẵn. Để cập nhật:

1. Tải 4 vùng dữ liệu (dạng `{"values": [...]}`) vào một thư mục, ví dụ `raw/`:
   - `dtkh.json`: tab `(1) DTKH`, vùng `A2:AK`
   - `scn.json`: tab `(2) SCN`, vùng `A2:AK`
   - `bundle.json`: tab `BUNDLE RAW`, vùng `A1:I`
   - `td.json`: tab `2026 Tn` mới nhất của bảng theo dõi tiến độ, vùng `A1:Z`
2. Chạy `python3 tools/build.py raw/`. Lệnh này ghi lại `index.html` và `version.json` (nếu dữ liệu có thay đổi).
3. Commit và push lên `main`. Người đang mở trang sẽ thấy popup "Có bản cập nhật mới" trong vòng 5 phút.

Chỉ sửa giao diện trong `tools/template.html`, không sửa trực tiếp `index.html`.
