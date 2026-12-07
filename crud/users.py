# 根据用户名查询数据库
from datetime import datetime, timedelta

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.users import User, UserToken
from schemas.users import UserRequest
from utils import security
import uuid
from utils.security import verify_password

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

# 生成token
async def create_token(db:AsyncSession,user_id:int):
    # 生成token + 设置过期时间 -> 查询数据库当前用户是否拥有token， 如果有token，更新，；没有，添加token
    token = str(uuid.uuid4())
    # timedelta(days=7，hours=2,minutes=30,seconds=10)  # 7天2小时30分钟10秒后过期
    expires_at=datetime.now()+timedelta(days=7)
    query = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(query)
    user_token = result.scalar_one_or_none()

    if user_token: # 如果存在，更新
        user_token.token = token
        user_token.expires_at = expires_at
    else: # 如果不存在，添加
        user_token=UserToken(user_id=user_id,token=token,expires_at=expires_at)
        db.add(user_token)
        await db.commit()
        await db.refresh(user_token)      # 从数据库读回最新的user

    return token

async def authenticate_user(db:AsyncSession,username:str,password:str):
    # 查询用户是否存在
    user = await get_user_by_username(username, db)
    if not user:
        return None
    if not security.verify_password(password, user.password):
        return None

    return user

# 根据token 查询用户 -> 验证token存在 -> token存在才能查询用户
async def get_user_by_token(token:str,db:AsyncSession):
    query = select(UserToken).where(UserToken.token == token)
    result=await db.execute(query)
    db_token=result.scalar_one_or_none()

    if not db_token or db_token.expires_at < datetime.now():
        return None
    select()
    query=select(User).where(User.id==db_token.user_id)
    result=await db.execute(query)
    return result.scalar_one_or_none()