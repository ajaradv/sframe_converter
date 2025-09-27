import os
import turicreate as tc

DATA_DIR = "/data"

def is_sframe_dir(path: str) -> bool:
    """Check if a directory looks like an SFrame (contains dir_archive.ini)."""
    return os.path.isdir(path) and os.path.exists(os.path.join(path, "dir_archive.ini"))

def main():
    for item in os.listdir(DATA_DIR):
        path = os.path.join(DATA_DIR, item)
        if is_sframe_dir(path):
            output_csv = os.path.join(DATA_DIR, f"{item}.csv")
            print(f"📂 Found SFrame: {path}")
            print(f"➡️  Exporting to {output_csv} ...")
            sf = tc.SFrame(path)
            sf.export_csv(output_csv)
            print(f"✅ Done: {output_csv}")

if __name__ == "__main__":
    main()
