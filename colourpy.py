from PIL import Image
import tkinter as tk
from tkinter import filedialog
import os

# ===== SETTINGS =====
NEW_COLOR = (0, 120, 255)  # Blue (R, G, B)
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

    # Create output path
    folder, filename = os.path.split(image_path)
    name, ext = os.path.splitext(filename)
    output_path = os.path.join(folder, f"{name}_blue{ext}")

    img.save(output_path)
    print(f"Saved: {output_path}")

def pick_file_and_process():
    root = tk.Tk()
    root.withdraw()  # Hide main window

    file_path = filedialog.askopenfilename(
        title="Select a logo",
        filetypes=[("Images", "*.png *.webp *.tiff")]
    )

    if file_path:
        recolor_logo(file_path, NEW_COLOR)
    else:
        print("No file selected.")

if __name__ == "__main__":
    pick_file_and_process()