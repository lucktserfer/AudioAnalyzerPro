import os
import json
import matplotlib.pyplot as plt
import librosa
import librosa.display
import numpy as np


def create_report(audio_path, json_path):


    with open(
        json_path,
        "r",
        encoding="utf-8"
    ) as f:

        data=json.load(f)



    report_dir = os.path.dirname(
        json_path
    )


    audio, sr = librosa.load(
        audio_path,
        sr=None
    )



    # -------------------
    # Waveform
    # -------------------

    plt.figure(
        figsize=(12,4)
    )


    librosa.display.waveshow(
        audio,
        sr=sr
    )


    plt.title(
        "Waveform"
    )


    waveform=os.path.join(
        report_dir,
        "waveform.png"
    )


    plt.savefig(
        waveform,
        bbox_inches="tight"
    )


    plt.close()



    # -------------------
    # Spectrum
    # -------------------

    spectrum=np.abs(
        np.fft.rfft(audio)
    )


    freq=np.fft.rfftfreq(
        len(audio),
        1/sr
    )


    plt.figure(
        figsize=(12,4)
    )


    plt.semilogx(
        freq,
        20*np.log10(
            spectrum+1e-9
        )
    )


    plt.title(
        "Frequency Spectrum"
    )


    plt.xlabel(
        "Hz"
    )


    plt.ylabel(
        "dB"
    )


    spectrum_file=os.path.join(
        report_dir,
        "spectrum.png"
    )


    plt.savefig(
        spectrum_file,
        bbox_inches="tight"
    )


    plt.close()



    # -------------------
    # Spectrogram
    # -------------------

    plt.figure(
        figsize=(12,5)
    )


    spec=librosa.amplitude_to_db(
        np.abs(
            librosa.stft(audio)
        ),
        ref=np.max
    )


    librosa.display.specshow(
        spec,
        sr=sr,
        x_axis="time",
        y_axis="hz"
    )


    plt.colorbar()



    spectrogram=os.path.join(
        report_dir,
        "spectrogram.png"
    )


    plt.savefig(
        spectrogram,
        bbox_inches="tight"
    )


    plt.close()



    # -------------------
    # HTML
    # -------------------

    html=f"""

<html>

<head>

<meta charset="UTF-8">

<title>
AudioAnalyzer Report
</title>


<style>

body {{
background:#111;
color:white;
font-family:Arial;
padding:40px;
}}

.card {{

background:#222;
padding:20px;
margin:20px;
border-radius:15px;

}}

img {{

width:100%;
border-radius:10px;

}}

.value {{

color:#00ffff;
font-size:22px;

}}

</style>


</head>



<body>


<h1>
AudioAnalyzer Pro Report
</h1>


<div class="card">

<h2>
Loudness
</h2>


<p>
LUFS:
<span class="value">
{data["loudness"]["LUFS_integrated"]}
</span>
</p>


<p>
Peak:
{data["loudness"]["Peak"]}
</p>


<p>
Crest:
{data["loudness"]["Crest_factor_dB"]}
</p>


</div>



<div class="card">

<h2>
Rhythm
</h2>


<p>
BPM:
{data["rhythm"]["BPM"]}
</p>

</div>



<div class="card">

<h2>
Frequency Balance
</h2>


<pre>
{json.dumps(
data["frequency_balance"],
indent=2
)}
</pre>


</div>



<div class="card">

<h2>
Waveform
</h2>

<img src="waveform.png">


</div>



<div class="card">

<h2>
Spectrum
</h2>

<img src="spectrum.png">


</div>



<div class="card">

<h2>
Spectrogram
</h2>

<img src="spectrogram.png">


</div>



</body>

</html>

"""


    html_file=os.path.join(
        report_dir,
        "report.html"
    )


    with open(
        html_file,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(html)



    return html_file