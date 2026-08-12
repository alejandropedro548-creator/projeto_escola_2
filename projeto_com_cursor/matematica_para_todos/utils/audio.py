"""
Reprodução de feedback sonoro via HTML/JavaScript embutido.
"""

import base64
import os
from pathlib import Path

import streamlit.components.v1 as components

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

SOUND_FILES = {
    "click": "click.mp3",
    "correct": "correct.mp3",
    "wrong": "wrong.mp3",
    "victory": "victory.mp3",
}


def _load_audio_base64(sound_name: str) -> str:
    """Carrega arquivo de áudio e retorna string base64, ou vazio se não encontrado."""
    filename = SOUND_FILES.get(sound_name)
    if not filename:
        return ""

    base_name = Path(filename).stem
    candidates = [
        ASSETS_DIR / f"{base_name}.wav",
        ASSETS_DIR / f"{base_name}.mp3",
        ASSETS_DIR / filename,
    ]

    filepath = None
    for candidate in candidates:
        if candidate.exists():
            filepath = candidate
            break

    if filepath is None:
        return ""

    try:
        with open(filepath, "rb") as f:
            data = f.read()
        mime = "audio/mpeg" if filepath.suffix == ".mp3" else "audio/wav"
        encoded = base64.b64encode(data).decode("utf-8")
        return f"data:{mime};base64,{encoded}"
    except OSError:
        return ""


def _get_web_audio_fallback_js() -> str:
    """
    JavaScript para gerar tons via Web Audio API quando arquivos não existem.
    """
    return """
    function playTone(frequency, duration, type) {
        try {
            const ctx = new (window.AudioContext || window.webkitAudioContext)();
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();
            osc.connect(gain);
            gain.connect(ctx.destination);
            osc.type = 'sine';
            osc.frequency.value = frequency;
            gain.gain.setValueAtTime(0.3, ctx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + duration);
            osc.start(ctx.currentTime);
            osc.stop(ctx.currentTime + duration);
        } catch(e) {}
    }

    function playClickFallback() { playTone(800, 0.08, 'click'); }
    function playCorrectFallback() {
        playTone(523, 0.15, 'correct');
        setTimeout(() => playTone(659, 0.15, 'correct'), 150);
        setTimeout(() => playTone(784, 0.2, 'correct'), 300);
    }
    function playWrongFallback() {
        playTone(300, 0.2, 'wrong');
        setTimeout(() => playTone(250, 0.25, 'wrong'), 200);
    }
    function playVictoryFallback() {
        [523, 659, 784, 1047].forEach((f, i) => {
            setTimeout(() => playTone(f, 0.2, 'victory'), i * 150);
        });
    }
    """


def play_sound(sound_name: str, sound_enabled: bool) -> None:
    """
    Reproduz um som via componente HTML.
    sound_name: 'click', 'correct', 'wrong', 'victory'
    """
    if not sound_enabled:
        return

    audio_data = _load_audio_base64(sound_name)

    html = f"""
    <script>
    {_get_web_audio_fallback_js()}

    (function() {{
        const audioData = "{audio_data}";
        const soundType = "{sound_name}";

        function playFromFile() {{
            if (!audioData) return false;
            try {{
                const audio = new Audio(audioData);
                audio.volume = 0.5;
                audio.play().catch(() => false);
                return true;
            }} catch(e) {{
                return false;
            }}
        }}

        if (!playFromFile()) {{
            switch(soundType) {{
                case 'click': playClickFallback(); break;
                case 'correct': playCorrectFallback(); break;
                case 'wrong': playWrongFallback(); break;
                case 'victory': playVictoryFallback(); break;
            }}
        }}
    }})();
    </script>
    """

    components.html(html, height=0, width=0)


def play_click_sound(sound_enabled: bool) -> None:
    play_sound("click", sound_enabled)


def play_correct_sound(sound_enabled: bool) -> None:
    play_sound("correct", sound_enabled)


def play_wrong_sound(sound_enabled: bool) -> None:
    play_sound("wrong", sound_enabled)


def play_victory_sound(sound_enabled: bool) -> None:
    play_sound("victory", sound_enabled)
