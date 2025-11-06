# PDF Cropper

Dự án cắt ảnh từ file PDF với các tham số tùy chỉnh.

## Tính năng

- Cắt ảnh từ file PDF với kích thước và vị trí tùy chỉnh
- Hỗ trợ nhiều trang PDF
- Xuất ảnh dưới dạng PNG
- Tham số mặc định: Width=1170px, Height=1840px, Position X=180px, Position Y=185px

## Cài đặt

1. Cài đặt Python 3.7+ nếu chưa có
2. Cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

3. Cài đặt poppler-utils (cần thiết cho pdf2image):

**Ubuntu/Debian:**
```bash
sudo apt-get install poppler-utils
```

**CentOS/RHEL:**
```bash
sudo yum install poppler-utils
```

**macOS:**
```bash
brew install poppler
```

## Sử dụng

### Cách sử dụng cơ bản (với tham số mặc định):

```bash
python pdf_cropper.py path/to/your/file.pdf
```

### Cách sử dụng với tham số tùy chỉnh:

```bash
python pdf_cropper.py path/to/your/file.pdf --width 1170 --height 1840 --pos-x 180 --pos-y 185
```

### Các tùy chọn có sẵn:

- `pdf_path`: Đường dẫn đến file PDF (bắt buộc)
- `--output, -o`: Thư mục lưu ảnh đã cắt (mặc định: cropped_images)
- `--width, -w`: Chiều rộng vùng cắt (px, mặc định: 1170)
- `--height, -h`: Chiều cao vùng cắt (px, mặc định: 1840)
- `--pos-x, -x`: Vị trí X của vùng cắt (px, mặc định: 180)
- `--pos-y, -y`: Vị trí Y của vùng cắt (px, mặc định: 185)

### Ví dụ:

```bash
# Sử dụng tham số mặc định
python pdf_cropper.py document.pdf

# Tùy chỉnh kích thước và vị trí
python pdf_cropper.py document.pdf --width 1000 --height 1500 --pos-x 100 --pos-y 200

# Chỉ định thư mục output
python pdf_cropper.py document.pdf --output my_cropped_images
```

## Kết quả

- Script sẽ tạo thư mục `cropped_images` (hoặc thư mục bạn chỉ định)
- Mỗi trang PDF sẽ được cắt và lưu dưới dạng file PNG riêng biệt
- Tên file: `page_001.png`, `page_002.png`, ...

## Lưu ý

- Độ phân giải mặc định là 300 DPI để đảm bảo chất lượng ảnh tốt
- Nếu vùng cắt vượt quá kích thước ảnh, script sẽ tự động điều chỉnh
- Script sẽ hiển thị thông tin về kích thước ảnh gốc và ảnh đã cắt

## Xử lý lỗi

Nếu gặp lỗi, hãy kiểm tra:
1. File PDF có tồn tại không
2. Đã cài đặt đầy đủ các thư viện chưa
3. Đã cài đặt poppler-utils chưa
4. Quyền truy cập file và thư mục 