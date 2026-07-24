import os
import json

from feedback_engine import generate_feedback


def build_final_report(
        json_path
):

    with open(
        json_path,
        "r",
        encoding="utf-8"
    ) as f:

        report = json.load(f)



    feedback = generate_feedback(
        report
    )


    report["feedback"] = feedback



    with open(
        json_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            report,
            f,
            indent=4,
            ensure_ascii=False
        )



    html_path = (
        os.path.splitext(
            json_path
        )[0]
        +
        ".html"
    )



    html = f"""

<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">


<title>
AudioAnalyzer Pro Report
</title>


<style>

body {{

background:#101010;
color:white;
font-family:Arial;
padding:40px;

}}


.card {{

background:#222;
padding:25px;
border-radius:15px;
margin-bottom:20px;

}}


.warning {{

color:#ffaa00;

}}


.danger {{

color:#ff5555;

}}


.good {{

color:#55ff88;

}}


.value {{

color:#00ffff;
font-size:22px;

}}

</style>


</head>


<body>


<h1>
🎧 AudioAnalyzer Pro
</h1>



<div class="card">

<h2>
Mix Feedback
</h2>


"""


    for item in feedback:


        html += f"""

<p class="{item['type']}">

<b>
{item['area']}
</b>

<br>

{item['message']}

</p>

"""


    html += """

</div>


<div class="card">

<h2>
Main Metrics
</h2>


<p>
LUFS:
<span class="value">
"""


    html += str(
        report["loudness"]
        ["LUFS_integrated"]
    )


    html += """

</span>

</p>


<p>
BPM:
"""


    html += str(
        report["rhythm"]
        ["BPM"]
    )


    html += """

</p>


</div>


</body>

</html>

"""



    with open(
        html_path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(html)



    return html_path