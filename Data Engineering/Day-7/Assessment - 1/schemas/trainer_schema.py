from pydantic import BaseModel, ConfigDict, Field, EmailStr


class TrainerBase(BaseModel):
    Trainer_id:int=Field(ge=1)
    Trainer_name: str = Field(max_length=100)
    Trainer_email: EmailStr
    Trainer_technology: str = Field(max_length=100)
    Trainer_experience: int
    Trainer_city: str = Field(max_length=10)
    Trainer_hourlyrate: int


class TrainerCreate(TrainerBase):
    pass


class TrainerResponse(TrainerBase):
    Trainer_id: int

    model_config = ConfigDict(from_attributes=True)
 