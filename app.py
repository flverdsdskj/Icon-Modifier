from PIL import Image
import tkinter as tk
from tkinter import filedialog

def make_square(img_path, output_path, bg_color=(255, 255, 255)):
    img = Image.open(img_path)
    width, height = img.size
    size = max(width, height)  # 取长边作为正方形边长
    
    # 创建新画布
    new_img = Image.new("RGB", (size, size), bg_color)
    # 计算居中位置并粘贴原图
    new_img.paste(img, ((size - width) // 2, (size - height) // 2))
    new_img.save(output_path)

def select_files():
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    
    # 选择输入图片
    input_path = filedialog.askopenfilename(
        title="选择要处理的图片",
        filetypes=[("图片文件", "*.jpg;*.jpeg;*.png;*.bmp"), ("所有文件", "*.*")]
    )
    
    if not input_path:  # 如果用户取消了选择
        print("未选择输入图片")
        return
    
    # 选择输出位置
    output_path = filedialog.asksaveasfilename(
        title="选择保存位置",
        defaultextension=".jpg",
        filetypes=[("JPEG 图片", "*.jpg"), ("PNG 图片", "*.png"), ("所有文件", "*.*")]
    )
    
    if not output_path:  # 如果用户取消了选择
        print("未选择输出位置")
        return
    
    # 处理图片
    make_square(input_path, output_path)
    print(f"图片已保存到: {output_path}")

if __name__ == "__main__":
    select_files()