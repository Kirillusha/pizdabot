from fastapi import FastAPI
from fastapi import HTTPException
from database import Database
from models import UserBot

app = FastAPI()
db = Database("userbots.db")

@app.post("/userbots/", response_model=UserBot)
def create_userbot(userbot: UserBot):
    db.add_userbot(userbot)
    return userbot

@app.get("/userbots/")
def read_userbots():
    return db.get_userbots()

@app.delete("/userbots/{userbot_id}")
def delete_userbot(userbot_id: int):
    db.delete_userbot(userbot_id)
    return {"message": f"Userbot with id {userbot_id} has been deleted."}