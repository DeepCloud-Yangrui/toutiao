from fastapi import Header, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from config.db_conf import get_db
from crud import users

# 整合 根据Token查询用户，最终返回用户
async def get_current_user(
        authorization:str=Header(...,alias="Authorization"),
        db:AsyncSession=Depends(get_db)
):
    # Bearer xxxxxxxxxxx
    # token = authorization.split(" ")[1]
    # 或者这么写：
    token=str(authorization)
    user = await users.get_user_by_token(token, db)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="无效的令牌或已经过期的令牌")

    return user
#