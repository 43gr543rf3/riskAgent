from fastapi import FastAPI
from api.routes import router
from config.settings import PROJECT_NAME, VERSION
import uvicorn

app = FastAPI(title=PROJECT_NAME, version=VERSION)

# 挂载独立Agent路由
app.include_router(router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok", "app": PROJECT_NAME}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
