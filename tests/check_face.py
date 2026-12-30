"""Check the first-launch diagonal clock on a headless emulator."""
import sys

from PIL import Image

platform, path = sys.argv[1:]
image = Image.open(path).convert("RGB")
width, height = image.size
assert image.size == {"emery": (200, 228), "flint": (144, 168)}[platform], image.size

def clock_pixels(box, field):
    count = 0
    for red, green, blue in image.crop(box).get_flattened_data():
        if platform == "flint":
            matches = red == green == blue == 255
        elif field == "hours":
            matches = blue > green + 20 and green > red + 30
        else:
            matches = abs(blue - green) < 20 and green > red + 30
        count += matches
    return count


upper_left = (0, 0, width * 2 // 3, height // 2)
lower_right = (width // 3, height // 2, width, height)
for box, field in [(upper_left, "hours"), (lower_right, "minutes")]:
    assert clock_pixels(box, field) > width * height // 30, f"Missing {field} on {platform}"
