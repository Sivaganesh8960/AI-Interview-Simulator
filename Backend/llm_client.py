import os
import json
from typing import Dict, Any, Optional

from openai import OpenAI




def _client():

    return OpenAI(

        api_key=os.getenv(
            "OPENAI_API_KEY"
        ),

        base_url=os.getenv(
            "OPENAI_BASE_URL"
        ) or None

    )






def generate_json(
    prompt: str,
    *,
    schema_desc: str,
    model: Optional[str] = None
) -> Dict[str,Any]:


    if not os.getenv("OPENAI_API_KEY"):


        return fallback_json()



    try:


        m = model or os.getenv(
            "OPENAI_MODEL",
            "gpt-4o-mini"
        )



        response = _client().chat.completions.create(


            model=m,


            messages=[


                {
                    "role":"system",
                    "content":
                    "You are an expert interviewer. Return only JSON."
                },


                {
                    "role":"user",
                    "content":
                    f"""
Schema:
{schema_desc}


Task:

{prompt}
"""
                }


            ],


            response_format={
                "type":"json_object"
            },


            temperature=0.2

        )



        text = response.choices[0].message.content



        return json.loads(text)



    except Exception as e:


        print(
            "LLM JSON ERROR:",
            e
        )


        return fallback_json()








def fallback_json():


    return {


        "scores":[


            {
                "criterion":"Relevance",
                "score":3,
                "max":5,
                "evidence":"Basic answer"
            },


            {
                "criterion":"Technical accuracy",
                "score":3,
                "max":5,
                "evidence":"Partially correct"
            },


            {
                "criterion":"Clarity",
                "score":3,
                "max":5,
                "evidence":"Understandable"
            },


            {
                "criterion":"Depth",
                "score":2,
                "max":5,
                "evidence":"Needs more explanation"
            },


            {
                "criterion":"Examples",
                "score":2,
                "max":5,
                "evidence":"Few examples"
            }

        ],



        "overall":{


            "summary":
            "Answer evaluated using fallback scoring.",


            "final_score":60,


            "weak_areas":[
                "Add more technical depth"
            ],


            "improvements":[
                "Explain with examples",
                "Mention real projects"
            ]

        },



        "follow_up_questions":[

            "Can you explain your approach?",
            "What challenges did you face?"

        ]

    }









def generate_text(
    prompt:str,
    *,
    model:Optional[str]=None
):


    if not os.getenv("OPENAI_API_KEY"):

        return (
            "AI response unavailable. "
            "Configure OPENAI_API_KEY."
        )



    try:


        m = model or os.getenv(
            "OPENAI_MODEL",
            "gpt-4o-mini"
        )



        response = _client().chat.completions.create(


            model=m,


            messages=[

                {
                    "role":"system",
                    "content":
                    "You are an AI interview coach."
                },


                {
                    "role":"user",
                    "content":prompt
                }

            ],


            temperature=0.3

        )


        return response.choices[0].message.content.strip()



    except Exception as e:


        print(
            "TEXT LLM ERROR:",
            e
        )


        return "Unable to generate AI response."