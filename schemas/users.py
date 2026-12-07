from typing import Optional

from pydantic import BaseModel
from pydantic import Field
from pydantic import ConfigDict



class UserRequest(BaseModel):
    username: str
    password: str

# user基础类
class UserInfoBase(BaseModel):
    """
    用户信息基础数据模型
    """
    nickname: Optional[str] = Field(None, max_length=50, description="昵称")
    avatar: Optional[str] = Field(None, max_length=255, description="头像URL")
    gender: Optional[str] = Field(None, max_length=10, description="性别")
    bio: Optional[str] = Field(None, max_length=500, description="个人简介")


# 定义user_info对应 的类 ：继承自user基础类   +   Info类（id、用户名）
class UserInfoResponse(UserInfoBase):
    id:int
    username: str

    # 模型类配置
    model_config = ConfigDict(
        from_attributes=True  # 允许从ORM对象属性中取值
    )

# data 数据类型
class UserAuthResponse(BaseModel):
    token:str
    user_info:UserInfoResponse=Field(...,alias="userInfo")

    # 模型类配置
    model_config = ConfigDict(
        populate_by_name=True,# 别名跟字段名兼容，有alias时需要设置这个参数
        from_attributes=True # 允许从ORM对象属性中取值
    )