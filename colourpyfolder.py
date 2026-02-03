from PIL import Image
import tkinter as tk
from tkinter import filedialog
import os

# ===== SETTINGS =====
NEW_COLOR = (0, 120, 255)  # Blue (R, G, B)
SUPPORTED_EXTS = (".png", ".webp", ".tiff")
# ====================

def recolor_logo(image_path, new_color):
    img = Image.open(image_path).convert("RGBA")
    data = img.getdata()

    new_data = []
    for r, g, b, a in data:
        if a != 0:  # Non-transparent pixel
            new_data.append((*new_color, a))
        else:
            new_data.append((r, g, b, a))

    img.putdata(new_data)

    # Output path
    folder, filename = os.path.split(image_path)
    name, ext = os.path.splitext(filename)
    output_path = os.path.join(folder, f"{name}_blue{ext}")

    img.save(output_path)
    print(f"Saved: {output_path}")

def process_folder(folder_path):
    files = os.listdir(folder_path)
    count = 0

    for file in files:
        if file.lower().endswith(SUPPORTED_EXTS) and not file.endswith("_blue.png"):
            full_path = os.path.join(folder_path, file)
            recolor_logo(full_path, NEW_COLOR)
            count += 1

    print(f"\nDone! Processed {count} images.")

def pick_folder_and_process():
    root = tk.Tk()
    root.withdraw()

    folder = filedialog.askdirectory(title="Select folder with logos")

    if folder:
        process_folder(folder)
    else:
        print("No folder selected.")

if __name__ == "__main__":
    pick_folder_and_process()