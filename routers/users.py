from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from config.db_conf import get_db
from schemas.users import UserRequest
from crud import users
from fastapi import HTTPException

router = APIRouter(prefix="/api/user", tags=["users"])

@router.post("/register")
async def register(user_data:UserRequest,db:AsyncSession=Depends(get_db)):   # 用户信息， 数据库会话依赖项

    existing_user = await users.get_user_by_username(user_data.username,db)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户名已存在")
    user = await users.create_user(db,user_data)
    return {
        "code": 200,
        "message": "注册成功",
        "data": {
          "token": "用户访问令牌",
          "userInfo": {
            "id": user.id,
            "username": user.username,
            "bio": user.bio,
            "avatar": user.avatar
    }
  }
}