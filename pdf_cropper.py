#!/usr/bin/env python3
"""
PDF Cropper - Cắt ảnh từ file PDF với các tham số cố định (gán sẵn trong code)
"""

import os
import sys
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')

try:
    from pdf2image import convert_from_path
    from PIL import Image
    import img2pdf
    from PyPDF2 import PdfReader
except ImportError as e:
    print(f"Lỗi: Thiếu thư viện cần thiết. Hãy cài đặt: pip install -r requirements.txt")
    print(f"Chi tiết lỗi: {e}")
    sys.exit(1)

class PDFCropper:
    def __init__(self, x1: int, y1: int, x2: int, y2: int):
        """
        Khởi tạo PDF Cropper với 4 điểm vùng cắt
        Args:
            x1, y1: Góc trên trái
            x2, y2: Góc dưới phải
        """
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def crop_pdf(self, pdf_path: str, output_pdf: str = "cropped_output.pdf") -> None:
        """
        Cắt ảnh từ file PDF theo 4 điểm và lưu thành 1 file PDF duy nhất (dùng file tạm, không giữ tất cả ảnh trong RAM)
        Args:
            pdf_path: Đường dẫn đến file PDF
            output_pdf: Đường dẫn file PDF đầu ra
        """
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"Không tìm thấy file PDF: {pdf_path}")
        print(f"Đang xử lý file PDF: {pdf_path}")
        print(f"Vùng cắt: ({self.x1}, {self.y1}) -> ({self.x2}, {self.y2})")
        try:
            reader = PdfReader(pdf_path)
            total_pages = len(reader.pages)
            temp_files = []
            for page_num in range(1, total_pages+1):
                print(f"Đang cắt trang {page_num}/{total_pages}...")
                images = convert_from_path(pdf_path, dpi=300, first_page=page_num, last_page=page_num)
                cropped_image = self._crop_image(images[0])
                temp_path = f"_crop_temp_{page_num:04d}.png"
                cropped_image.save(temp_path, "PNG")
                temp_files.append(temp_path)
            # Ghép các file PNG thành 1 file PDF
            with open(output_pdf, "wb") as f:
                f.write(img2pdf.convert(temp_files))
            print(f"\nHoàn thành! Đã lưu tất cả trang đã cắt vào: {output_pdf}")
            # Xóa file tạm
            for temp_path in temp_files:
                try:
                    os.remove(temp_path)
                except Exception as e:
                    print(f"Không xóa được file tạm {temp_path}: {e}")
        except Exception as e:
            print(f"Lỗi khi xử lý PDF: {e}")
            raise

    def _crop_image(self, image: Image.Image) -> Image.Image:
        """
        Cắt ảnh theo 4 điểm đã định
        Args:
            image: Ảnh PIL để cắt
        Returns:
            Ảnh đã cắt
        """
        img_width, img_height = image.size
        print(f"Kích thước ảnh gốc: {img_width}x{img_height}px")
        left = max(0, self.x1)
        top = max(0, self.y1)
        right = min(self.x2, img_width)
        bottom = min(self.y2, img_height)
        if left >= right or top >= bottom:
            raise ValueError(f"Vùng cắt không hợp lệ: ({left}, {top}) -> ({right}, {bottom})")
        cropped = image.crop((left, top, right, bottom))
        print(f"Kích thước ảnh đã cắt: {cropped.size[0]}x{cropped.size[1]}px")
        return cropped

def select_crop_area(image_path: str):
    """
    Hiển thị ảnh và cho phép người dùng chọn 2 điểm (góc trên trái và góc dưới phải) bằng chuột.
    Trả về (x1, y1, x2, y2)
    """
    img = Image.open(image_path)
    fig, ax = plt.subplots()
    ax.imshow(img)
    coords = []
    def onclick(event):
        if event.xdata is not None and event.ydata is not None:
            coords.append((int(event.xdata), int(event.ydata)))
            print(f"Clicked: ({int(event.xdata)}, {int(event.ydata)})")
            if len(coords) == 2:
                plt.close()
    cid = fig.canvas.mpl_connect('button_press_event', onclick)
    plt.title("Click 2 điểm: Góc trên trái và góc dưới phải")
    plt.show()
    if len(coords) == 2:
        (x1, y1), (x2, y2) = coords
        # Đảm bảo x1 < x2, y1 < y2
        x1, x2 = sorted([x1, x2])
        y1, y2 = sorted([y1, y2])
        print(f"Chọn vùng crop: ({x1}, {y1}) -> ({x2}, {y2})")
        return x1, y1, x2, y2
    else:
        raise Exception("Bạn chưa chọn đủ 2 điểm!")

if __name__ == "__main__":
    pdf_path = "/home/nguyentin/drop_pdf/Machine Learning Cơ Bản - Vũ Hữu Tiệp.pdf"
    output_pdf = "cropped_output.pdf"
    # Chuyển trang thứ 20 thành ảnh tạm để chọn vùng crop
    temp_img = "_temp_page20.png"
    images = convert_from_path(pdf_path, dpi=300, first_page=20, last_page=20)
    images[0].save(temp_img)
    print("Hãy chọn vùng crop trên trang thứ 20!")
    x1, y1, x2, y2 = select_crop_area(temp_img)
    os.remove(temp_img)
    cropper = PDFCropper(x1=x1, y1=y1, x2=x2, y2=y2)
    cropper.crop_pdf(pdf_path, output_pdf)