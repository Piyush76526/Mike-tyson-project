import shutil
from tkinter import Tk
from tkinter.filedialog import askopenfilename

ASCII_CHARS = " .:-=+*#%@"

def get_terminal_size():
    size = shutil.get_terminal_size()
    return size.columns, size.lines - 2

def read_pgm(path):
    with open(path, "rb") as f:
        if f.readline().strip() != b"P5":
            raise ValueError("Only P5 PGM supported")

        line = f.readline()
        while line.startswith(b"#"):
            line = f.readline()

        width, height = map(int, line.split())
        maxval = int(f.readline())
        pixels = list(f.read())

    return width, height, pixels

def enhance_contrast(pixel):
    if pixel < 60:
        return 0
    elif pixel < 120:
        return 80
    elif pixel < 180:
        return 160
    else:
        return 255

def pgm_to_ascii(pixels, width, height):
    term_w, term_h = get_terminal_size()

    scale_x = width / term_w
    scale_y = height / term_h

    ascii_img = ""
    for y in range(term_h):
        for x in range(term_w):
            px = int(x * scale_x)
            py = int(y * scale_y)

            pixel = pixels[py * width + px]
            pixel = enhance_contrast(pixel)

            ascii_img += ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]

        ascii_img += "\n"

    return ascii_img

Tk().withdraw()

filename = askopenfilename(
    title="Select Madonna PGM Image",
    filetypes=[("PGM files", "*.pgm")]
)

if not filename:
    print("No file selected")
    exit()

w, h, pixels = read_pgm(filename)

print("\n--- ASCII ART OF MADONNA ---\n")
print(pgm_to_ascii(pixels, w, h))
