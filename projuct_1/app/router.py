from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import session
from typing import List
from .model import TOdo
from .pymodel import TodoCreate,TodoUpdate,Todo
from .basemodel import get_db

#在这些库当中:
# APIRouter是创建实例化
# HTTPException是自定义错误类型的(raise HTTPException(
# status_code,
# detail(内容)
# ))
# status是自定义状态码
# Depends是和会话一起使用的(db:session=Depends(get_db))
# List是只有在多个GET查找是用得到

#具体的实例化内容
router=APIRouter(
    prefix='/todos',
    #在接下来的每个接口都会有这个前缀
    tags=['todos']
)

#必须记住在所有到的接口中:
# 只有删除是没有响应的
# 只有创建和更新是需要进行验证的

#创建对应的接口
@router.post('/',status_code=status.HTTP_201_CREATED,response_model=Todo)   #响应
def create_todo(
        todo:TodoCreate,
        db:session=Depends(get_db)
        #函数参数:必须要有会话
):
    #将pydantic模型转换为数据库模型
    todo=Todo(
        title=todo.title,
        description=todo.description,
        completed=todo.completed
    )

    #添加到数据库上面，对数据库上的数据进行更新
    db.add(todo)
    db.commit()
    db.refresh(todo)

    return todo

#获取单个对应的接口
#有路径参数:todo_id
@router.get("/{todo_id}",response_model=Todo)
def get_todo(
        todo_id:int,
        db:session=Depends(get_db)
):
    #查找id为todo.id的数据
    todo=db.query(TOdo).filter(TOdo.id==todo_id).frist()

    #如果没有找到的话,自定义错误
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return todo

#获取多个对应的接口
#有两个查询参数:skip,limit
@router.get("/",response_model=List[Todo])
def get_todo_all(
        skip:int=0,
        limit:int=100,
        db:session=Depends(get_db)
):
    # 查找skip:int=0,到limit:int=100,的多条数据
    todos=db.query(TOdo).offset(skip).limit(limit).all()

    # 如果没有找到的话,自定义错误
    if todos is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return todos

#更新对应的接口
@router.put("/{todo_id",response_model=Todo)
def update_todo(
        todo_id:int,
        todo_update:TodoUpdate,
        db:session=Depends(get_db)
):
    #先找到后再去更新
    todo=db.query(TOdo).filter(TOdo.id==todo_id).frist()

    # 如果没有找到的话,自定义错误
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    #更新对应的操作
    update_data=todo_update.model_dump(exclude_unset=True)
    for key,value in update_data.items():
        setattr(todo,key,value)

    # 添加到数据库上面，对数据库上的数据进行更新
    db.add(todo)
    db.commit()
    db.refresh(todo)

    return todo

#删除对应的接口
@router.delete("/{todo_id")
def delete_todo(
        todo_id:int,
        db:session=Depends(get_db)
):
    #先找到后再去删除
    todo=db.query(TOdo).filter(TOdo.id==todo_id).first()

    # 如果没有找到的话,自定义错误
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    #对其进行删除
    todo.delete()

    #删除后更新数据库
    db.commit()

    #此时因为是删除，所以不需要返回任何内容
    return