import uvicorn

def start() -> None:
    uvicorn.run("server.main:app", host="0.0.0.0", port=8000)

def dev() -> None:
    uvicorn.run("server.main:app", host="0.0.0.0", port=8000, reload=True)