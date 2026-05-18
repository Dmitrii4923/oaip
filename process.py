import os
import sys
import time
from pil import image
from multiprocessing import pool

src_dir = "image"
dst_dir = "processed"
size = (800, 600)


def ensure_dst_dir():
    os.makedirs(dst_dir, exist_ok=true)


def get_images():
    return [
        os.path.join(src_dir, f)
        for f in os.listdir(src_dir)
        if f.lower().endswith(".jpg")
    ]


def process_image(img_path):
    with image.open(img_path) as img:
        img = img.rotate(90, expand=true)
        img = img.resize(size, image.lanczos)
        img = img.convert("l")
        base = os.path.basename(img_path)
        out_path = os.path.join(dst_dir, f"out_{base}")
        img.save(out_path)
    return out_path


def run_sequential():
    images = get_images()
    start = time.perf_counter()
    for path in images:
        process_image(path)
    elapsed = time.perf_counter() - start
    print(f"последовательный: {elapsed:.4f} s")
    return elapsed


def run_parallel():
    images = get_images()
    start = time.perf_counter()
    with pool() as pool:
        pool.map(process_image, images)
    elapsed = time.perf_counter() - start
    print(f"параллельный:   {elapsed:.4f} s")
    return elapsed


if __name__ == "__main__":
    ensure_dst_dir()
    if len(sys.argv) > 1:
        mode = sys.argv[1]
        if mode == "seq":
            run_sequential()
        elif mode == "par":
            run_parallel()
    else:
        run_sequential()
        run_parallel()