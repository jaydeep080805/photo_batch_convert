import os
from PIL import Image
import pillow_heif

# input the folder you would like the photos to convert from
input_folder = ""

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".heic"):
        # gets the path of the heif file
        heif_path = os.path.join(input_folder, filename)

        # splits the heif file path and replaces .heif with .jpg
        jpg_path = os.path.join(input_folder, filename.rsplit(".", 1)[0] + ".jpg")

        # stores the information from the heif file
        heif_file = pillow_heif.read_heif(heif_path)

        # stores the image data
        # gets the data from the heif file
        image = Image.frombytes(
            heif_file.mode,
            heif_file.size,
            heif_file.data,
            "raw",
            heif_file.mode,
            heif_file.stride,
        )

        # saves the image file with the file path and extension name as a .jpg file
        image.save(jpg_path, "JPEG")
        print(f"Converted {filename} -> {os.path.basename(jpg_path)}")

print("Done converting all HEIC files.")
