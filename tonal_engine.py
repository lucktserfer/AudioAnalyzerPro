import librosa
import numpy as np


NOTE_NAMES = [
    "C",
    "C#",
    "D",
    "D#",
    "E",
    "F",
    "F#",
    "G",
    "G#",
    "A",
    "A#",
    "B"
]


def detect_key(path):

    audio, sr = librosa.load(
        path,
        sr=None
    )


    chroma = librosa.feature.chroma_cqt(
        y=audio,
        sr=sr
    )


    chroma_mean = np.mean(
        chroma,
        axis=1
    )


    key_index = np.argmax(
        chroma_mean
    )


    key = NOTE_NAMES[
        key_index
    ]


    major_score = np.mean(
        chroma_mean
    )


    return {

        "key":
        key,

        "scale":
        "major",

        "confidence":
        round(
            float(
                chroma_mean[key_index]
                /
                np.sum(chroma_mean)
            ),
            3
        )

    }