from PIL import Image
import os

# Path to the generated image
img_path = r"C:\Users\sogra\.gemini\antigravity\brain\d087b6a6-a03b-4b2c-b7e7-b879756a16d8\cute_bear_icon_1776631285128.png"
output_path = "icon.ico"

if os.path.exists(img_path):
    img = Image.open(img_path)
    # Resize and save as ico
    icon_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    img.save(output_path, sizes=icon_sizes)
    print(f"[+] Icon saved to {output_path}")
else:
    print("[-] Source image not found.")
