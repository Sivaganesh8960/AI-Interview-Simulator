from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

import os
import re
import time
import uuid


from Backend.resume_parser import extract_resume
from Backend.question_generator import generate_questions
from Backend.answer_evaluator import evaluate_answer



app = FastAPI()


# temporary session storage
app.state.sessions = {}



# static files
app.mount(
    "/static",
    StaticFiles(
        directory="Backend/static"
    ),
    name="static"
)



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)




UPLOAD_FOLDER = "Backend/uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)




def _safe_filename(filename: str):

    filename = os.path.basename(
        filename or "resume.pdf"
    )

    filename = re.sub(
        r"[^A-Za-z0-9._-]",
        "_",
        filename
    )

    return filename





@app.get("/")
def home():
    return FileResponse(
        "Backend/static/index.html"
    )

@app.post("/upload-resume")
async def upload_resume(
    file: UploadFile = File(...)
):

    try:


        filename = _safe_filename(
            file.filename
        )


        if not filename.lower().endswith(".pdf"):

            raise HTTPException(
                status_code=400,
                detail="Only PDF files allowed"
            )



        filepath = os.path.join(
            UPLOAD_FOLDER,
            filename
        )



        content = await file.read()



        with open(
            filepath,
            "wb"
        ) as f:

            f.write(content)




        resume_text = extract_resume(
            filepath
        )



        session_id = uuid.uuid4().hex



        app.state.sessions[session_id] = {


            "resume_text": resume_text,

            "created_at": time.time(),

            "role": None,

            "questions": [],

            "answers": {}

        }





        return {


            "status":"success",

            "message":"Resume uploaded successfully",

            "session_id":session_id

        }




    except HTTPException:

        raise



    except Exception as e:


        print(
            "UPLOAD ERROR:",
            e
        )


        raise HTTPException(

            status_code=500,

            detail=str(e)

        )







@app.get("/start-interview/{session_id}/{role:path}")
def start_interview(
    session_id:str,
    role:str
):


    if session_id not in app.state.sessions:

        raise HTTPException(
            status_code=400,
            detail="Invalid session. Upload resume first"
        )



    session = app.state.sessions[session_id]



    resume_text = session.get(
        "resume_text",
        ""
    )



    if not resume_text.strip():

        raise HTTPException(
            status_code=400,
            detail="Resume text missing"
        )




    questions = generate_questions(
        resume_text,
        role
    )



    session["role"] = role

    session["questions"] = questions





    return {


        "status":"success",

        "role":role,

        "session_id":session_id,

        "questions":questions

    }









class AnswerPayload(BaseModel):

    question_index:int

    answer_text:str







@app.post("/submit-answer/{session_id}")
def submit_answer(
    session_id:str,
    payload:AnswerPayload
):


    if session_id not in app.state.sessions:


        raise HTTPException(

            status_code=400,

            detail="Invalid session"

        )




    session = app.state.sessions[session_id]



    questions = session.get(
        "questions",
        []
    )


    role = session.get(
        "role",
        ""
    )




    if not questions:


        raise HTTPException(

            status_code=400,

            detail="Start interview first"

        )




    if payload.question_index >= len(questions):


        raise HTTPException(

            status_code=400,

            detail="Invalid question"

        )




    question = questions[
        payload.question_index
    ]




    evaluation = evaluate_answer(

        role=role,

        question=question,

        answer=payload.answer_text

    )




    session["answers"][
        str(payload.question_index)
    ] = {


        "question":question,

        "answer":payload.answer_text,

        "evaluation":evaluation

    }




    return {


        "status":"success",

        "evaluation":evaluation

    }








@app.get("/health")
def health():

    return {

        "status":"alive"

    }