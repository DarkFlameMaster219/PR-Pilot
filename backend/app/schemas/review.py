from typing import Literal
from pydantic import BaseModel,Field

class PRTarget(BaseModel):
    owner:str
    #仓库名
    repo:str
    pr_number:int=Field(...,ge=1)


class ChangedFile(BaseModel):
    #文件相对路径
    filename:str
    status:str
    additions:int=Field(...,ge=0)
    deletions:int=Field(...,ge=0)
    #diff片段
    patch:str=""

class ReviewIssue(BaseModel):
    file:str
    #问题行号
    line:int=Field(...,ge=1)
    severity:Literal["high","medium","low"]
    category:Literal["bug","security","performance","style"]
    title:str=Field(...,min_length=1,max_length=120)
    description:str
    suggestion:str


class ReviewResult(BaseModel):
    pr_url:str
    summary:str
    issues:list[ReviewIssue]=Field(default_factory=list)
