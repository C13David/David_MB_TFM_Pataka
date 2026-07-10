from pathlib import Path
import random

SEED = 1234
VAL_RATIO = 0.2  # 40 train / 10 val por grupo con 50 sujetos

# ==== CONFIGURACIÓN SIMPLE ====
#DATASET = "pc_gita" 
DATASET = "neurovoz"

# Raíz del proyecto: /home/jovyan/David_TFM_Pataka
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_FOLDER_MAP = {
    "pc_gita": "pc_gita",
    "neurovoz": "neurovoz",
}

ROOT = PROJECT_ROOT / "data" / "pataka" / DATASET_FOLDER_MAP[DATASET] / "normalizado" / "BigVSAN"
OUTDIR = PROJECT_ROOT / "src" / "BigVSAN" / "filelists" / DATASET
OUTDIR.mkdir(parents=True, exist_ok=True)

def subject_id_from_name(path: Path) -> str:
    stem = path.stem
    if stem.endswith("_pataka"):
        return stem[:-len("_pataka")]
    return stem


def build_group_filelists(group: str):
    group_dir = ROOT / group
    wavs = sorted(group_dir.glob("*.wav"))
    assert wavs, f"No se encontraron wavs en {group_dir}"

    # 1 fichero = 1 sujeto en tu caso, pero lo comprobamos igualmente
    subject_to_relpath = {}
    duplicates = {}
    for wav in wavs:
        sid = subject_id_from_name(wav)
        rel_no_ext = f"{group}/{wav.stem}"
        if sid in subject_to_relpath:
            duplicates.setdefault(sid, []).append(rel_no_ext)
        else:
            subject_to_relpath[sid] = rel_no_ext

    if duplicates:
        raise RuntimeError(f"Hay sujetos repetidos en {group}: {duplicates}")

    subjects = sorted(subject_to_relpath.keys())
    rng = random.Random(SEED)
    rng.shuffle(subjects)

    n_val = max(1, round(len(subjects) * VAL_RATIO))
    val_subjects = sorted(subjects[:n_val])
    train_subjects = sorted(subjects[n_val:])

    train_lines = [subject_to_relpath[s] for s in train_subjects]
    val_lines = [subject_to_relpath[s] for s in val_subjects]

    train_path = OUTDIR / f"pataka_{group.lower()}_train.txt"
    val_path = OUTDIR / f"pataka_{group.lower()}_val.txt"

    train_path.write_text("\n".join(train_lines) + "\n", encoding="utf-8")
    val_path.write_text("\n".join(val_lines) + "\n", encoding="utf-8")

    print(f"[{group}]")
    print(f"  total subjects/files: {len(subjects)}")
    print(f"  train: {len(train_lines)} -> {train_path}")
    print(f"  val:   {len(val_lines)} -> {val_path}")
    print(f"  first train entry: {train_lines[0] if train_lines else 'NONE'}")
    print(f"  first val entry:   {val_lines[0] if val_lines else 'NONE'}")


if __name__ == "__main__":
    build_group_filelists("HC")
    build_group_filelists("PD")