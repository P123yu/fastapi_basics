from pydantic import BaseModel, ConfigDict

class UserBase(BaseModel):
    name: str
    email: str
    age: int
    has_email: bool = False

class UserRequest(UserBase):
    pass

class UserResponse(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class User(UserResponse):
    pass
