from pydantic import BaseModel

class UserBot(BaseModel):
    id: int
    name: str
    api_id: int
    api_hash: str
    session_name: str