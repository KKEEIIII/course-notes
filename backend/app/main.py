from fastapi import FastAPI

app = FastAPI(title="校园课程笔记 API")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "校园课程笔记 API 正在运行"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}