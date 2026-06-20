from pydantic import BaseModel, EmailStr, Field

class ContactRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Имя отправителя")
    phone: str = Field(..., pattern=r'^\+?[0-9]{10,15}$', description="Номер телефона (с '+' или без)")
    email: EmailStr = Field(..., description="Email для ответа")
    comment: str = Field(..., min_length=1, max_length=5000, description="Текст обращения")

class ContactResponse(BaseModel):
    status: str
    message: str
    sentiment: dict
    generated_reply: str