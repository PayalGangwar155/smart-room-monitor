from pydantic import BaseModel

class Reading(BaseModel):
    device_id: str
    temperature: float
    humidity: float