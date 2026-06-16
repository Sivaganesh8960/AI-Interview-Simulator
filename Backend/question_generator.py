import random
import re


roles = {

"AI ML Engineer": {

"technical":[
"What is the difference between supervised and unsupervised learning?",
"Explain overfitting and how you prevent it.",
"Explain CNN architecture.",
"What is gradient descent?",
"What metrics do you use for ML model evaluation?",
"Explain bias variance tradeoff.",
"How do you handle an imbalanced dataset?",
"Explain feature selection techniques."
],

"scenario":[
"Your model performs well in training but poorly in testing. How will you debug it?",
"Your deployed ML model accuracy decreases. What steps will you take?",
"A client has very little data. How will you build an AI solution?"
]

},


"Data Scientist": {

"technical":[
"Explain your data preprocessing pipeline.",
"What is feature engineering?",
"Difference between regression and classification?",
"How do you detect outliers?",
"What is cross validation?",
"Explain hypothesis testing.",
"How do you communicate insights from data?"
],

"scenario":[
"A company wants customer churn prediction. How will you approach it?",
"Your analysis gives unexpected results. What will you verify?"
]

},


"Data Analyst": {

"technical":[
"What is SQL and why is it used?",
"Explain joins in SQL.",
"What are KPIs?",
"Explain data visualization principles.",
"What tools have you used for dashboards?",
"Difference between mean and median?"
],

"scenario":[
"A dashboard shows incorrect numbers. How will you debug it?",
"A business asks for sales insights. How will you analyze the data?"
]

},


"Python Developer": {

"technical":[
"Explain OOP concepts in Python.",
"Difference between list, tuple and set?",
"What are decorators?",
"Explain generators.",
"How does exception handling work?",
"Explain memory management in Python."
],

"scenario":[
"Your Python API is slow. How will you optimize it?",
"How will you design a scalable Python application?"
]

},



"Software Developer": {

"technical":[
"Explain SDLC phases.",
"What is the difference between process and thread?",
"Explain REST API.",
"What is version control?",
"Explain design patterns.",
"What is database normalization?"
],

"scenario":[
"A production bug appears suddenly. What will you do?",
"How will you improve application performance?"
]

},



"Full Stack Developer": {

"technical":[
"Explain frontend and backend communication.",
"What is REST API?",
"Explain authentication and authorization.",
"What is database indexing?",
"Explain MVC architecture.",
"What happens when a user opens a website?"
],

"scenario":[
"Design a scalable web application.",
"How will you secure a full stack application?"
]

},



"Cybersecurity Analyst": {

"technical":[
"What is encryption?",
"Difference between authentication and authorization?",
"What is a firewall?",
"Explain common cyber attacks.",
"What is hashing?",
"What is penetration testing?"
],

"scenario":[
"A company network is compromised. What steps will you take?",
"How will you secure a web application?"
]

},



"Cloud Engineer": {

"technical":[
"What is cloud computing?",
"Explain virtualization.",
"What is Docker?",
"What is Kubernetes?",
"Explain CI/CD pipeline.",
"What is load balancing?"
],

"scenario":[
"An application crashes after deployment. How will you troubleshoot?",
"How will you design a highly available cloud system?"
]

},



"DevOps Engineer": {

"technical":[
"What is CI/CD?",
"Explain Docker containers.",
"What is Infrastructure as Code?",
"What is monitoring?",
"Explain Git workflow.",
"What is deployment automation?"
],

"scenario":[
"A deployment failed in production. What will you check?",
"How will you reduce application downtime?"
]

}

}



def extract_projects(resume):

    projects=[]

    keywords=[
        "project",
        "developed",
        "built",
        "created",
        "implemented"
    ]

    lines=resume.split("\n")

    for line in lines:
        for word in keywords:
            if word.lower() in line.lower():
                projects.append(line.strip())

    return projects[:3]





def generate_questions(resume,role):

    questions=[]


    questions.append(
        "Tell me about yourself and your background."
    )


    projects = extract_projects(resume)


    if projects:

        questions.append(
            "Explain your project mentioned in your resume. What problem does it solve?"
        )

        questions.append(
            "What was your contribution in the project?"
        )

        questions.append(
            "What technical challenges did you face?"
        )


    if role in roles:

        questions.extend(
            roles[role]["technical"]
        )

        questions.extend(
            roles[role]["scenario"]
        )


    questions.extend([

        "Why should we hire you?",

        "What are your strengths and weaknesses?",

        "Describe a difficult problem you solved.",

        "Where do you see yourself in the next few years?"

    ])


    questions=list(set(questions))


    count=random.randint(8,12)


    return random.sample(
        questions,
        min(count,len(questions))
    )