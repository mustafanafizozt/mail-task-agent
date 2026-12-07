from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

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

class NewProject(BaseModel):
    project_id: str
    owner: str


@app.post("/process_email")  
def process_email(email:Email):
    owner = project_owners.get(email.project,"Sorumlu Bulunamadı")

    return{
        "subject" : email.subject,
        "body" : email.body,
        "owner" : owner
    }

@app.post("/projects",status_code=201)
def add_project(project: NewProject):
    if project.project_id in project_owners:
        raise HTTPException(status_code=409, detail="Mevcut proje")
    
    owner = project.owner
    project_id = project.project_id

    project_owners[project_id] = owner

    return {
        "project": project.project_id,
        "owner": project.owner,
    } 


@app.get("/projects/{project_id}")
def get_project_owner(project_id: str):
    special_owner = project_owners.get(project_id)

    if special_owner == None:
        raise HTTPException(status_code=404, detail="Proje bulunamadı")
    return {
        "project" : project_id,
        "ownew" : special_owner
    
    }
  
