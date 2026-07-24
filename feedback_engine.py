def generate_feedback(report):

    feedback = []


    # -----------------------
    # Loudness
    # -----------------------

    lufs = report["loudness"]["LUFS_integrated"]


    if lufs is not None:

        if lufs > -8:

            feedback.append({

                "type":"warning",

                "area":"Loudness",

                "message":
                f"Master is very loud ({lufs:.1f} LUFS). "
                "Possible loss of dynamics."

            })


        elif lufs < -18:

            feedback.append({

                "type":"info",

                "area":"Loudness",

                "message":
                f"Track is quiet ({lufs:.1f} LUFS). "
                "Check mastering level."

            })



    # -----------------------
    # Clipping
    # -----------------------

    clipping = (
        report["quality"]
        ["clipping_detected"]
    )


    if clipping:

        feedback.append({

            "type":"danger",

            "area":"Clipping",

            "message":
            "Digital clipping detected. "
            "Reduce limiter/input gain."

        })



    # -----------------------
    # Bass balance
    # -----------------------

    freq = report[
        "frequency_balance"
    ]


    bass = freq.get(
        "bass_60_250Hz",
        0
    )


    sub = freq.get(
        "sub_20_60Hz",
        0
    )



    if bass > 0.35:

        feedback.append({

            "type":"warning",

            "area":"Low End",

            "message":
            "Too much bass energy (60-250Hz). "
            "Mix may sound muddy."

        })


    if sub > 0.18:

        feedback.append({

            "type":"warning",

            "area":"Sub",

            "message":
            "Excessive sub frequencies. "
            "Check translation on small speakers."

        })



    # -----------------------
    # Stereo
    # -----------------------

    stereo = report["stereo"]


    if stereo.get(
        "available",
        False
    ):


        corr = stereo["correlation"]


        if corr < 0:

            feedback.append({

                "type":"danger",

                "area":"Stereo",

                "message":
                "Negative phase correlation. "
                "Possible mono cancellation."

            })


        if stereo["width"] > 0.85:

            feedback.append({

                "type":"warning",

                "area":"Stereo Width",

                "message":
                "Stereo image is very wide. "
                "Check mono compatibility."

            })



    # -----------------------
    # Crest factor
    # -----------------------

    crest = report[
        "loudness"
    ]["Crest_factor_dB"]


    if crest < 6:

        feedback.append({

            "type":"warning",

            "area":"Dynamics",

            "message":
            "Very compressed signal. "
            "Transients may be reduced."

        })



    if len(feedback)==0:

        feedback.append({

            "type":"good",

            "area":"Overall",

            "message":
            "No major problems detected."

        })


    return feedback