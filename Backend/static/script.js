let questions = [];
let index = 0;
let sessionId = null;



async function uploadResume(){

const file =
document.getElementById("resume").files[0];


if(!file){
    alert("Select resume first");
    return;
}


let formData = new FormData();

formData.append("file", file);



try{

document.getElementById("status").innerHTML =
"Uploading...";


const response = await fetch(
"/upload-resume",
{
method:"POST",
body:formData
}
);



const data = await response.json();



if(!response.ok){

throw new Error(
data.detail || "Upload failed"
);

}



sessionId = data.session_id;


if(!sessionId){

throw new Error(
"Session creation failed"
);

}



document.getElementById("status").innerHTML =
"Resume Uploaded ✅";


document.getElementById("statusBadge").innerHTML =
"Resume Ready";



}

catch(error){

console.log(error);

document.getElementById("status").innerHTML =
"Upload Failed ❌";

alert(error.message);

}

}





async function startInterview(){


let role =
document.getElementById("role").value;



if(!sessionId){

alert("Upload resume first");

return;

}



try{


const response = await fetch(
"/start-interview/"
+
encodeURIComponent(sessionId)
+
"/"
+
encodeURIComponent(role)
);



const data =
await response.json();



if(!response.ok){

throw new Error(
data.detail || "Failed"
);

}



questions =
data.questions || [];

index=0;


showQuestion();



}

catch(error){

alert(error.message);

}


}







function showQuestion(){


let box =
document.getElementById("questions");



if(index >= questions.length){

box.innerHTML =
`
<h2>
Interview Completed 🎉
</h2>
`;

return;

}



box.innerHTML =
`

<div class="question">


<h3>
Question ${index+1}/${questions.length}
</h3>


<p>
${questions[index]}
</p>


<textarea
id="answer"
placeholder="Type your answer">
</textarea>


<br>


<button onclick="submitCurrentAnswer()">
Submit & Score
</button>


<button onclick="nextQuestion()">
Next
</button>


</div>

`;

}







async function submitCurrentAnswer(){


const answer =
document.getElementById("answer").value;



if(!answer.trim()){

alert("Enter answer");

return;

}



try{


const response =
await fetch(
"/submit-answer/"
+
encodeURIComponent(sessionId),
{


method:"POST",


headers:{
"Content-Type":"application/json"
},


body:JSON.stringify({

question_index:index,

answer_text:answer

})


});



const data =
await response.json();



if(!response.ok){

throw new Error(
data.detail
);

}




const evaluation =
data.evaluation;



let msg =
`
AI Score: ${evaluation.final_score}/100


Feedback:
${evaluation.overall.summary}


Weak Areas:
${evaluation.overall.weak_areas.join("\n")}


Improvements:
${evaluation.overall.improvements.join("\n")}
`;



if(evaluation.follow_up_questions.length){

msg +=
`

Follow-up Questions:
${evaluation.follow_up_questions.join("\n")}
`;

}


alert(msg);



index++;

showQuestion();



}

catch(error){

alert(
"Evaluation failed: "
+
error.message
);


}


}






function nextQuestion(){

index++;

showQuestion();

}





function clearQuestions(){

questions=[];

index=0;

sessionId=null;


document.getElementById("questions").innerHTML="";

document.getElementById("status").innerHTML="";

}