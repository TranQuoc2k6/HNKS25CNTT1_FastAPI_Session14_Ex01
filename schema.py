from pydantic import BaseModel,Field,ConfigDict

class CreateBooks(BaseModel):
    title:str = Field(...)
    author: str = Field(...)
    category:str = Field(...)


class Response(BaseModel):
    id:int
    title:str 
    author: str 
    category:str 
    model_config = ConfigDict(from_attributes=True)

class UpdateColumns(BaseModel):
    title:str | None = None
    author: str | None = None
    category:str | None = None