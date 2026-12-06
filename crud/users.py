# 根据用户名查询数据库
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.users import User
from schemas.users import UserRequest
from utils import security

# 根据用户名查询数据库
async def get_user_by_username(username: str,db: AsyncSession):         # 有默认值的参数放在没有默认值参数的前面
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


# 创建用户
async def create_user(db: AsyncSession,user_data:UserRequest):
    # 先密码加密处理 -> add
    hashed_password = security.get_hashed_password(user_data.password)
    user=User(username=user_data.username,password=hashed_password)
    db.add(user)
    await db.commit()
    await db.refresh(user)      # 从数据库读回最新的user
    return user

