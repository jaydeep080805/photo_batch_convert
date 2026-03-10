import os
from PIL import Image
import pillow_heif

# input the folder you would like the photos to convert from
input_folder = ""

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".heic"):
        heif_path = os.path.join(input_folder, filename)
        jpg_path = os.path.join(input_folder, filename.rsplit(".", 1)[0] + ".jpg")

        heif_file = pillow_heif.read_heif(heif_path)
        image = Image.frombytes(
            heif_file.mode,
            heif_file.size,
            heif_file.data,
            "raw",
            heif_file.mode,
            heif_file.stride,
        )
        image.save(jpg_path, "JPEG")
        print(f"Converted {filename} -> {os.path.basename(jpg_path)}")

print("Done converting all HEIC files.")
