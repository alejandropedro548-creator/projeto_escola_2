"""
Script para gerar arquivos de áudio do jogo.
Executar uma vez: python scripts/generate_audio.py
"""

import wave
from pathlib import Path

import numpy as np

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
SAMPLE_RATE = 44100


def generate_tone(frequency: float, duration: float, volume: float = 0.4) -> np.ndarray:
    """Gera um tom senoidal."""
    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), False)
    tone = volume * np.sin(2 * np.pi * frequency * t)
    fade_samples = int(SAMPLE_RATE * 0.01)
    tone[:fade_samples] *= np.linspace(0, 1, fade_samples)
    tone[-fade_samples:] *= np.linspace(1, 0, fade_samples)
    return tone


def save_wav(filename: str, data: np.ndarray):
    """Salva array numpy como arquivo WAV."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    filepath = ASSETS_DIR / filename

    data = np.clip(data, -1.0, 1.0)
    int_data = (data * 32767).astype(np.int16)

    with wave.open(str(filepath), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(int_data.tobytes())

    print(f"  Criado: {filepath}")


def _convert_to_mp3(wav_name: str):
    """Converte WAV para MP3 usando ffmpeg, se disponível."""
    import shutil
    import subprocess

    wav_path = ASSETS_DIR / wav_name
    mp3_path = wav_path.with_suffix(".mp3")

    if shutil.which("ffmpeg"):
        try:
            subprocess.run(
                ["ffmpeg", "-y", "-i", str(wav_path), str(mp3_path)],
                capture_output=True,
                check=True,
            )
            print(f"  Convertido: {mp3_path}")
        except subprocess.CalledProcessError:
            print(f"  Aviso: conversão MP3 falhou para {wav_name}")
    else:
        print(f"  Aviso: ffmpeg não encontrado — apenas {wav_path.name} criado.")


def generate_click():
    """Som curto de clique."""
    tone = generate_tone(880, 0.06, 0.3)
    save_wav("click.wav", tone)
    _convert_to_mp3("click.wav")


def generate_correct():
    """Som agradável de acerto (ascendente)."""
    notes = [523.25, 659.25, 783.99]
    parts = [generate_tone(f, 0.12, 0.35) for f in notes]
    silence = np.zeros(int(SAMPLE_RATE * 0.02))
    audio = parts[0]
    for part in parts[1:]:
        audio = np.concatenate([audio, silence, part])
    save_wav("correct.wav", audio)
    _convert_to_mp3("correct.wav")


def generate_wrong():
    """Som de erro (descendente, não agressivo)."""
    notes = [400, 320]
    parts = [generate_tone(f, 0.18, 0.3) for f in notes]
    silence = np.zeros(int(SAMPLE_RATE * 0.05))
    audio = np.concatenate([parts[0], silence, parts[1]])
    save_wav("wrong.wav", audio)
    _convert_to_mp3("wrong.wav")


def generate_victory():
    """Som de comemoração (arpejo ascendente)."""
    notes = [523.25, 659.25, 783.99, 1046.50, 783.99, 1046.50]
    parts = [generate_tone(f, 0.15, 0.35) for f in notes]
    silence = np.zeros(int(SAMPLE_RATE * 0.03))
    audio = parts[0]
    for part in parts[1:]:
        audio = np.concatenate([audio, silence, part])
    save_wav("victory.wav", audio)
    _convert_to_mp3("victory.wav")


def main():
    print("Gerando arquivos de áudio...")
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    generate_click()
    generate_correct()
    generate_wrong()
    generate_victory()

    print("\nArquivos gerados em:", ASSETS_DIR)
    print("Os arquivos .wav funcionam localmente; .mp3 requer ffmpeg.")


if __name__ == "__main__":
    main()
