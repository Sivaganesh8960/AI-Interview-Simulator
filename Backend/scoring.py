from typing import Dict, Any





def safe_number(value, default=0):

    try:

        return float(value)

    except:

        return default







def rubric_score_from_llm(
    evaluation_json: Dict[str,Any]
):


    scores = (
        evaluation_json.get("scores")
        or []
    )


    overall = (
        evaluation_json.get("overall")
        or {}
    )



    final_score = overall.get(
        "final_score"
    )



    if final_score is not None:


        final_score = safe_number(
            final_score
        )


    else:


        total = 0
        maximum = 0



        for item in scores:


            score = safe_number(
                item.get("score")
            )


            max_score = safe_number(
                item.get("max"),
                5
            )


            total += score

            maximum += max_score



        if maximum:

            final_score = (
                total / maximum
            ) * 100

        else:

            final_score = 0






    final_score = min(
        100,
        max(
            0,
            final_score
        )
    )





    return {


        "final_score":
            round(
                final_score,
                2
            ),


        "overall":
            {


            "summary":
            overall.get(
                "summary",
                "No summary available"
            ),


            "weak_areas":
            overall.get(
                "weak_areas",
                []
            ),


            "improvements":
            overall.get(
                "improvements",
                []
            )


            },



        "scores":
            scores,



        "follow_up_questions":
            evaluation_json.get(
                "follow_up_questions",
                []
            )

    }