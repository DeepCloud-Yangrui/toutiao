from fastapi import FastAPI
from routers import news
app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello this is toutiao-backend"}
@app.get("/test")
async def test():
    return {"message": "test!!!"}

# 挂载路由/注册路由
app.include_router(news.router)