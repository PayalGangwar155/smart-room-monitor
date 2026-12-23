from pydantic import BaseModel, Field

class Reading(BaseModel):
    device_id: str = Field(min_length=1, max_length=50)
    temperature: float = Field(ge=-40, le=80)
    humidity: float = Field(ge=0, le=100)

class Device(BaseModel):
    device_id: str = Field(min_length=1, max_length=50)
    name: str = Field(min_length=1, max_length=100)