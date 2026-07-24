import librosa
import numpy as np
import pyloudnorm as pyln


def analyze_audio(path):

    audio, sr = librosa.load(
        path,
        sr=None,
        mono=False
    )

    # stereo / mono

    if audio.ndim == 1:
        mono = audio
        channels = 1
    else:
        mono = np.mean(audio, axis=0)
        channels = audio.shape[0]


    duration = librosa.get_duration(
        y=mono,
        sr=sr
    )


    # -------------------------
    # Loudness
    # -------------------------

    meter = pyln.Meter(sr)

    try:
        lufs = meter.integrated_loudness(
            mono
        )
    except:
        lufs = None


    rms = np.sqrt(
        np.mean(
            mono ** 2
        )
    )


    peak = np.max(
        np.abs(mono)
    )


    crest = (
        20*np.log10(
            peak / rms
        )
        if rms > 0 else 0
    )


    # -------------------------
    # Spectrum
    # -------------------------

    centroid = np.mean(
        librosa.feature.spectral_centroid(
            y=mono,
            sr=sr
        )
    )


    rolloff = np.mean(
        librosa.feature.spectral_rolloff(
            y=mono,
            sr=sr
        )
    )


    flatness = np.mean(
        librosa.feature.spectral_flatness(
            y=mono
        )
    )


    # -------------------------
    # BPM
    # -------------------------

    tempo, beats = librosa.beat.beat_track(
        y=mono,
        sr=sr
    )


    # -------------------------
    # Frequency balance
    # -------------------------

    fft = np.abs(
        np.fft.rfft(mono)
    )

    freqs = np.fft.rfftfreq(
        len(mono),
        1/sr
    )


    bands = {

        "sub_20_60Hz":
            (20,60),

        "bass_60_250Hz":
            (60,250),

        "low_mid_250_500Hz":
            (250,500),

        "mid_500_2000Hz":
            (500,2000),

        "high_mid_2k_5kHz":
            (2000,5000),

        "presence_5k_10kHz":
            (5000,10000),

        "air_10k_20kHz":
            (10000,20000)
    }


    frequency = {}

    total = np.sum(fft)


    for name,(low,high) in bands.items():

        mask = (
            (freqs >= low)
            &
            (freqs <= high)
        )


        energy = np.sum(
            fft[mask]
        )


        frequency[name] = round(
            float(energy / total)
            if total else 0,
            5
        )


    # -------------------------
    # Stereo
    # -------------------------

    stereo = {

        "available": False

    }


    if audio.ndim > 1:

        left = audio[0]
        right = audio[1]


        correlation = np.corrcoef(
            left,
            right
        )[0,1]


        mid = (left + right)/2
        side = (left - right)/2


        mid_energy = np.mean(
            mid**2
        )

        side_energy = np.mean(
            side**2
        )


        width = (
            side_energy /
            (mid_energy + side_energy)
        )


        stereo = {

            "available": True,

            "width":
                float(width),

            "correlation":
                float(correlation),

            "mono_safe":
                bool(correlation > 0)

        }


    # -------------------------
    # Quality
    # -------------------------

    clipped = np.sum(
        np.abs(mono) >= 0.999
    )


    clipping_percent = (
        clipped /
        len(mono)
    ) * 100



    return {


        "file": {

            "duration_seconds":
                round(duration,3),

            "sample_rate":
                sr,

            "channels":
                channels

        },


        "loudness": {

            "LUFS_integrated":
                lufs,

            "RMS":
                float(rms),

            "Peak":
                float(peak),

            "Crest_factor_dB":
                float(crest)

        },


        "rhythm": {

            "BPM":
                float(tempo),

            "beat_count":
                len(beats)

        },


        "spectral": {

            "centroid_Hz":
                float(centroid),

            "rolloff_Hz":
                float(rolloff),

            "flatness":
                float(flatness)

        },


        "frequency_balance":
            frequency,


        "stereo":
            stereo,


        "quality": {

            "clipping_percent":
                float(clipping_percent),

            "clipping_detected":
                bool(
                    clipping_percent > 0.01
                )

        }

    }