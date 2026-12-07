from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from config.db_conf import get_db
from models.users import User
from schemas.users import UserRequest
from crud import users
from fastapi import HTTPException

from schemas.users import UserAuthResponse,UserInfoResponse
from utils.response import success_response
from utils.auth import get_current_user

router = APIRouter(prefix="/api/user", tags=["users"])

@router.post("/register")
async def register(user_data:UserRequest,db:AsyncSession=Depends(get_db)):   # 用户信息， 数据库会话依赖项

    existing_user = await users.get_user_by_username(user_data.username,db)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户名已存在")
    user = await users.create_user(db,user_data)
    token = await users.create_token(db,user.id)

    response_data = UserAuthResponse(token=token, userInfo=UserInfoResponse.model_validate(user))
    return success_response(data=response_data)

@router.post("/login")
async def login(user_data:UserRequest,db:AsyncSession=Depends(get_db)):   # 用户信息， 数据库会话依赖项

    # 登录逻辑：验证用户是否存在 -> 验证密码 -> 生成token -> 响应结果
    user = await users.authenticate_user(db, user_data.username, user_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    token =await users.create_token(db,user.id)
    response_data=UserAuthResponse(token=token,userInfo=UserInfoResponse.model_validate(user))
    return success_response(message="登录成功",data=response_data)

# 查token查用户 -> 封装crud -> 功能整合成一个工具函数 -> 通过依赖注入直接导入使用
@router.get("/info")
async def get_user_info(user:User=Depends(get_current_user)):  # 用户信息， 数据库会话依赖项

    return success_response(message="获取用户信息成功",data=UserInfoResponse.model_validate(user))