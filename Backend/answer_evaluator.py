from typing import Dict, Any


from Backend.llm_client import generate_json
from Backend.scoring import rubric_score_from_llm





RUBRIC_SCHEMA_DESC = """
{
 "scores":[
   {
    "criterion":"string",
    "score":0,
    "max":5,
    "evidence":"string"
   }
 ],

 "overall":
 {
   "summary":"string",
   "final_score":0,
   "weak_areas":["string"],
   "improvements":["string"]
 },

 "follow_up_questions":["string"]
}
"""





def evaluate_answer(
    *,
    role:str,
    question:str,
    answer:str,
    model=None
) -> Dict[str,Any]:


    prompt = f"""

You are an expert technical interviewer.

Evaluate the candidate answer.

Role:
{role}


Interview Question:
{question}


Candidate Answer:
{answer}


Evaluate on:

1. Relevance
2. Technical accuracy
3. Explanation clarity
4. Depth
5. Examples


Return ONLY JSON.

Generate follow-up questions if the answer is weak.

"""



    try:


        evaluation = generate_json(

            prompt,

            schema_desc=RUBRIC_SCHEMA_DESC,

            model=model

        )


        return rubric_score_from_llm(
            evaluation
        )



    except Exception as e:


        print(
            "Evaluation error:",
            e
        )


        return {


            "final_score":0,


            "scores":[

                {
                    "criterion":"Evaluation",
                    "score":0,
                    "max":5,
                    "evidence":"AI evaluator unavailable"
                }

            ],


            "overall":{

                "summary":
                "Unable to evaluate answer currently",

                "final_score":0,

                "weak_areas":[
                    "AI evaluation service unavailable"
                ],

                "improvements":[
                    "Try again"
                ]

            },


            "follow_up_questions":[

                "Can you explain your answer with an example?"

            ]

        }