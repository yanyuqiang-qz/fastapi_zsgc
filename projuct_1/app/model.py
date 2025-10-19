from sqlalchemy import Column,Integer,String,Boolean
from .basemodel import Base

class TOdo(Base):
    #指定这个类对应的数据表
    __tablename__="todos"

    id = Column(Integer, primary_key=True, index=True)
    # Column: 定义一个数据库列
    # Integer: 整数类型
    # primary_key=True: 这是主键，唯一标识每行数据
    # index=True: 为此列创建索引，加快查询速度

    # 3. 定义title字段
    title = Column(String(100), nullable=False)
    # String(100): 最大长度100的字符串
    # nullable=False: 此字段不能为空（必须提供值）

    # 4. 定义description字段
    description = Column(String(500), nullable=True)
    # String(500): 最大长度500的字符串
    # nullable=True: 此字段可以为空（可选）

    # 5. 定义completed字段
    completed = Column(Boolean, default=False)
    # Boolean: 布尔类型（True/False）