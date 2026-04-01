from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from contextlib import asynccontextmanager
from utils import init_ocr, process_image

# 1. 定义全局变量来存储你的 OCR 引擎
ocr_engine = None


# 2. 使用 lifespan 在服务启动时只初始化一次模型
@asynccontextmanager
async def lifespan(app: FastAPI):
    global ocr_engine
    print("加载 OCR 模型到显存...")
    ocr_engine = init_ocr()
    print("加载完毕")
    yield
    print("释放显存...")
    ocr_engine = None


app = FastAPI(lifespan=lifespan)


# 定义请求结构
class OCRRequest(BaseModel):
    image_paths: list[str]
    only_white_bg: bool = True
    zh_texts: bool = True


# 3. 提供一个内网调用的 API 接口
@app.post("/ocr")
async def api_ocr(req: OCRRequest):
    """处理单张图片的完整流程，复用全局 ocr_engine"""

    global ocr_engine

    return process_image(
        ocr_engine,
        req.image_paths,
        req.only_white_bg,
        req.zh_texts,
    )


# if __name__ == "__main__":
#     uvicorn.run(
#         "ocr_server:app",
#         host="127.0.0.1",
#         port=8001,
#         reload=True,
#     )
