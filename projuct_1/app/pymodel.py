from pydantic import BaseModel
from typing import Optional
#这个库是用于定义可选类型的

#这个类是创建、更新、响应的父类
class TodoBase(BaseModel):
    title:str
    description:Optional[str]=None

#这个类是创建类
class TodoCreate(TodoBase):
    completed:bool=False

#这个类是更新类
class TodoUpdate(TodoBase):
    title:Optional[str]=None
    description:Optional[str]=None
    completed:Optional[bool]=None

#这个类是响应类
class Todo(TodoBase):
    id:int
    completed:bool
    #这个类是为了将数据库模型转换为pydantic模型
    class Config():
        from_attributes=True