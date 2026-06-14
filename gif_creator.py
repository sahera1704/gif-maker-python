from PIL import Image
import os

frames_folder = "frames"
output_gif = "output/animation.gif"

images = []

target_size = (800, 800)

for file in sorted(os.listdir(frames_folder)):
    if file.endswith((".jpg", ".jpeg", ".png")):
        image_path = os.path.join(frames_folder, file)

        img = Image.open(image_path)

        img = img.resize(target_size)

        images.append(img)

if images:
    images[0].save(
        output_gif,
        save_all=True,
        append_images=images[1:],
        duration=200,
        loop=0
    )

    print("GIF created successfully!")

else:
    print("No images found in frames folder.")