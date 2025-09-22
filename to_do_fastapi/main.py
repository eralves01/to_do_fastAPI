from fastapi import Depends, FastAPI

from to_do_fastapi.common.security import get_current_user
from to_do_fastapi.auth import routers as authRouter
from to_do_fastapi.users import routers as userRouter

app = FastAPI()

app.include_router(authRouter.router)
app.include_router(userRouter.router)

@app.get("/me")
def me(user=Depends(get_current_user)):
    return {"email": user["sub"]}

@app.get("/")
def hello_world():
    return {"message": "Hello World"}