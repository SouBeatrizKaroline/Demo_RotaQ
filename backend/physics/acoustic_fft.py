import numpy as np


def analyze_acoustic_frame(pcm_samples: np.ndarray, sample_rate: int = 44100) -> dict:
    """Calcula pressão sonora estimada dB(A) e energia na faixa crítica de 2–5 kHz via FFT."""
    if len(pcm_samples) == 0:
        return {"dba": 40.0, "critical_band_ratio": 0.0}
    windowed = pcm_samples * np.hanning(len(pcm_samples))
    spectrum = np.abs(np.fft.rfft(windowed))
    freqs = np.fft.rfftfreq(len(windowed), d=1.0 / sample_rate)

    rms = np.sqrt(np.mean(pcm_samples ** 2)) + 1e-9
    dba = float(np.clip(20 * np.log10(rms) + 94.0, 30.0, 110.0))

    crit_mask = (freqs >= 2000.0) & (freqs <= 5000.0)
    total_energy = float(np.sum(spectrum ** 2)) + 1e-9
    crit_energy = float(np.sum(spectrum[crit_mask] ** 2))
    return {
        "dba": round(dba, 1),
        "critical_band_ratio": round(crit_energy / total_energy, 3),
    }
