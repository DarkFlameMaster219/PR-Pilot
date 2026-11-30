from fastapi import FastAPI

#创建FastAPI实例
app = FastAPI(title="PR-Pilot API", version="0.1.0")

@app.get("/health")
def health_check() -> dict[str,str]:
    #返回python字典，FastAPI会自动转换成JSON响应体
    return {"status":"ok","service":"pr-pilot"}
