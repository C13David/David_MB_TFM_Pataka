from pathlib import Path
import shutil

PROJECT_ROOT = Path(__file__).resolve().parents[3]
BIGVSAN_ROOT = Path(__file__).resolve().parents[1]

# ==== CONFIGURACIÓN SIMPLE ====
DATASET = "pc_gita"   
#DATASET = "neurovoz"

DATASET_FOLDER_MAP = {
    "pc_gita": "pc_gita",
    "neurovoz": "neurovoz",
}

DATA_ROOT = PROJECT_ROOT / "data" / "pataka" / DATASET_FOLDER_MAP[DATASET] / "normalizado" / "BigVSAN"
OUT_ROOT = BIGVSAN_ROOT / "inference_inputs" / DATASET

SPECS = [
    ("hc", BIGVSAN_ROOT / "filelists" / DATASET / "pataka_hc_val.txt"),
    ("pd", BIGVSAN_ROOT / "filelists" / DATASET / "pataka_pd_val.txt"),
]

def read_lines(path: Path):
    return [x.strip() for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]

def main():
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    for tag, filelist in SPECS:
        outdir = OUT_ROOT / f"{tag}_val"
        outdir.mkdir(parents=True, exist_ok=True)

        lines = read_lines(filelist)
        for rel in lines:
            src = DATA_ROOT / f"{rel}.wav"
            dst = outdir / src.name
            if not src.exists():
                raise FileNotFoundError(src)
            shutil.copy2(src, dst)

        print(f"{tag}: {len(lines)} wavs copied to {outdir}")

if __name__ == "__main__":
    main()