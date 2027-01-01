import os
import sys

TEXT = "Receipt #0001 | 100/100 | You cut every \"I feel\" from the 3am report and kept only timestamps 03:47 04:12 04:58 because your body knows the patient before your mind names it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = f"{TEXT}\n"
    if not (1 <= len(content) <= 400 and content.strip()):
        raise ValueError("validation failed")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(f"{path} {len(content)}")

if __name__ == "__main__":
    main()
