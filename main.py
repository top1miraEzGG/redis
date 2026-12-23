import redis
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()
r = redis.Redis(host="localhost", port=6379, db=0, socket_connect_timeout=2)


def redis_ok():
    try:
        return r.ping()
    except redis.exceptions.RedisError:
        return False


@app.get("/", response_class=HTMLResponse)
def index():
    if redis_ok():
        status = "Redis подключён"
        color = "green"
    else:
        status = "Redis недоступен"
        color = "red"
    return f"<h1 style='color:{color}'>{status}</h1>"
