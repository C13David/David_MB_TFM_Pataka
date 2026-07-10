import os
import re
from pathlib import Path
import argparse
import numpy as np
import torch
import torchaudio

from torchmetrics.audio import (
    PerceptualEvaluationSpeechQuality,
    ShortTimeObjectiveIntelligibility,
)

from torcheval.metrics import FrechetAudioDistance


def load_audio(path: Path):
    """
    Carga audio WAV usando soundfile para evitar dependencias de TorchCodec.
    Devuelve tensor [channels, time] y sample rate.
    """
    import soundfile as sf
    import torch
    import numpy as np

    audio, sr = sf.read(path, dtype="float32", always_2d=True)

    # soundfile devuelve [time, channels]; torch usa [channels, time]
    audio = torch.from_numpy(audio.T.copy())

    return audio, sr

def preprocess_audio(audio: torch.Tensor, sr: int, target_sr: int) -> torch.Tensor:
    """Mono, resample y normalización a [-1, 1]."""
    if audio.shape[0] > 1:
        audio = audio.mean(dim=0, keepdim=True)

    if sr != target_sr:
        audio = torchaudio.transforms.Resample(sr, target_sr)(audio)

    max_val = torch.abs(audio).max()
    if max_val > 0:
        audio = audio / max_val

    return audio


def stem_key(path: Path) -> str:
    """
    Empareja originales y generados de forma robusta.

    Casos soportados:
    - original: paciente01_pataka.wav               -> paciente01_pataka
    - generado: paciente01_pataka_generated.wav     -> paciente01_pataka
    - generado: paciente01_pataka_g_600000_generated.wav -> paciente01_pataka
    """
    stem = path.stem

    # caso: xxx_g_600000_generated
    stem = re.sub(r"_g_\d+_generated$", "", stem)

    # caso: xxx_generated
    stem = re.sub(r"_generated$", "", stem)

    return stem


def load_wavs_from_dir(folder: Path):
    return sorted([p for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".wav"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--real_dir", required=True, help="Carpeta con WAVs originales")
    parser.add_argument("--gen_dir", required=True, help="Carpeta con WAVs generados")
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--metric_sr", type=int, default=16000, choices=[16000], help="SR para PESQ/STOI")
    parser.add_argument("--mode", choices=["wb"], default="wb", help="PESQ wideband a 16 kHz")
    args = parser.parse_args()

    device = torch.device(args.device)
    torch.manual_seed(0)

    real_dir = Path(args.real_dir)
    gen_dir = Path(args.gen_dir)

    assert real_dir.exists(), f"No existe real_dir: {real_dir}"
    assert gen_dir.exists(), f"No existe gen_dir: {gen_dir}"

    real_files = load_wavs_from_dir(real_dir)
    gen_files = load_wavs_from_dir(gen_dir)

    print(f"Originales encontrados: {len(real_files)}")
    print(f"Generados encontrados : {len(gen_files)}")

    # índice de generados por clave
    gen_map = {}
    for g in gen_files:
        gen_map.setdefault(stem_key(g), []).append(g)

    pesq_metric = PerceptualEvaluationSpeechQuality(args.metric_sr, args.mode).to(device)
    stoi_metric = ShortTimeObjectiveIntelligibility(args.metric_sr).to(device)
    fad_metric = None
    fad_error = None
    
    try:
        fad_metric = FrechetAudioDistance.with_vggish(device=device)
        print("FAD activado correctamente.")
    except Exception as e:
        fad_error = str(e)
        print(f"[AVISO] FAD desactivado: {fad_error}")

    pesq_scores = []
    stoi_scores = []
    skipped = []
    paired = 0

    for ref_path in real_files:
        key = stem_key(ref_path)

        if key not in gen_map:
            skipped.append((ref_path.name, "---", "sin correspondencia"))
            continue

        # Si hubiese más de un generado por clave, evaluamos todos
        for gen_path in gen_map[key]:
            try:
                ref_audio, sr_ref = load_audio(ref_path)
                gen_audio, sr_gen = load_audio(gen_path)

                ref_audio = preprocess_audio(ref_audio, sr_ref, args.metric_sr).to(device)
                gen_audio = preprocess_audio(gen_audio, sr_gen, args.metric_sr).to(device)

                min_len = min(ref_audio.shape[-1], gen_audio.shape[-1])

                if min_len < args.metric_sr // 4:
                    raise ValueError("audio < 250 ms tras preprocesado")

                ref_a = ref_audio[..., :min_len]
                gen_a = gen_audio[..., :min_len]

                pesq_res = pesq_metric(preds=gen_a, target=ref_a).item()
                stoi_res = stoi_metric(preds=gen_a, target=ref_a).item()

                pesq_scores.append(pesq_res)
                stoi_scores.append(stoi_res)

                if fad_metric is not None:
                    fad_metric.update(preds=gen_a, targets=ref_a)

                paired += 1

            except Exception as e:
                skipped.append((ref_path.name, gen_path.name, str(e)))

    print("\n" + "=" * 60)
    print("RESULTADOS")
    print("=" * 60)

    if pesq_scores:
        avg_pesq = float(np.mean(pesq_scores))
        avg_mos = (avg_pesq - 1) * 4 / 3.5 + 1
        avg_stoi = float(np.mean(stoi_scores))

        if fad_metric is not None:
            try:
                fad_value = fad_metric.compute().item()
            except Exception as e:
                fad_value = None
                fad_error = str(e)
        else:
            fad_value = None

        print(f"Parejas evaluadas : {paired}")
        print(f"Average PESQ      : {avg_pesq:.4f}")
        print(f"Approx. MOS       : {avg_mos:.4f}")
        print(f"Average STOI      : {avg_stoi:.4f}")

        if fad_value is not None:
            print(f"FAD               : {fad_value:.4f}")
        else:
            print(f"FAD               : -- (error: {fad_error})")
    else:
        print("No se ha podido calcular ninguna métrica.")

    if skipped:
        print("\n" + "=" * 60)
        print("OMITIDOS")
        print("=" * 60)
        for r, g, e in skipped:
            print(f"Ref: {r} | Gen: {g} | Error: {e}")


if __name__ == "__main__":
    main()