from fastapi import FastAPI
from app.router import router
from contextlib import asynccontextmanager
from app.basemodel import test_connection,Base

#这是一个生命的说明
@asynccontextmanager
async def app_1(app:FastAPI):
    if test_connection():
        Base.metadata.create_all(bind=test_connection())
        print("数据库初始化成功√")
    else:
        print("我无法初始化数据库×")
    yield

#创建一个实例,其中:
# title:名字
# description:描述
# version:版本
app=FastAPI(
    title='fastapi应用',
    description='这是一个非常简单的fastapi后端应用',
    version='1.0.0',
    app_1=app_1
)

#这个是注册路由
app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Todo API 正在运行"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host='0.0.0.0', port=8000, reload=True)