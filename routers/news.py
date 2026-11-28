from fastapi import APIRouter

# 创建router实例
router = APIRouter(prefix="/api/news",tags=["news"])

@router.get("/categories")
async def get_categories():
    return {"msg":"分类成功"}