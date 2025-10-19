from sqlalchemy import create_engine
#这个库是用于创建数据库引擎
from sqlalchemy.ext.declarative import declarative_base
#这个库是用于创建Base基类
from sqlalchemy.orm import sessionmaker
#这个库是用于创建会话
import os
#用于获取.env中定义的连接参数
from sqlalchemy import text
#这个库是用于测试数据库连接的

DB_HOST=os.getenv("DB_HOST")
DB_POST=os.getenv("DB_POST")
DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_NAME=os.getenv("DB_NAME")

#数据库连接的公式:mysql+pymysql://{用户名}:{密码}@{主机}:{端口号}/{数据库名}
SQLAl=f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_POST}/{DB_NAME}"

#创建引擎
engine=create_engine(
    SQLAl,
    pool_size=5,
    max_overflow=10,
    pool_recycle=3600
)

#创建会话
session_factory=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

#创建基类(Base)
Base=declarative_base()

#定义会话函数
def get_db():
    db = session_factory()
    try:
        yield db
    finally:
        db.close()

#定义数据库连接测试函数
def test_connection():
    """测试数据库连接是否正常"""
    try:
        # 使用引擎直接连接
        with engine.connect() as conn:
            # 使用 text() 包装 SQL 语句
            result = conn.execute(text("SELECT 1"))
            print("✅ 数据库连接成功!")
            print("测试查询结果:", result.scalar())  # 应该返回1
        return True
    except Exception as e:
        print("❌ 数据库连接失败!")
        print("错误详情:", str(e))
        return False