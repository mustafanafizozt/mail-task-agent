from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

project_owners = {
    "A" : "Ahmet",
    "B" :  "Ayşe",
    "nafiz" : "Nafiz"
}

class Email(BaseModel):
    subject : str
    body: str
    project : str | None = None


@app.post("/process_email")  
def process_email(email:Email):
    owner = project_owners.get(email.project,"Sorumlu Bulunamadı")

    return{
        "subject" : email.subject,
        "body" : email.body,
        "owner" : owner
    }