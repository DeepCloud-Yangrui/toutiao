from fastapi import APIRouter,Depends
from crud import news
from config.db_conf import get_db
# 创建router实例
router = APIRouter(prefix="/api/news",tags=["news"])

# 接口实现流程
# 1.模块化路由 -> API接口规范文档
# 2.定义模型类 -> 数据库表（数据库设计文档）
# 3.在CRUD文件夹里面创建文件，封装操作数据库的方法
# 4.在路由处理函数里面调用CRUD封装好的方法，响应结果



@router.get("/categories")
async def get_categories(skip:int=0,limit:int=100,db=Depends(get_db)):
    # 先获取数据库里面的新闻分类数据 -> 先定义模型类 -> 封装查询数据的方法
    categories=await news.get_categories(db,skip, limit)
    return {
        "code":200,
        "message":"获取新闻分类成功",
        "data":categories
    }