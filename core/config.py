import os
from pydantic import BaseModel

class Config(BaseModel):
    openai_api_key: str = ""
    google_api_key: str = ""
    
    @classmethod
    def load(cls):
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY", ""),
            google_api_key=os.getenv("GOOGLE_API_KEY", "")
        )
