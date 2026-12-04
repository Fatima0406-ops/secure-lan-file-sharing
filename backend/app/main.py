from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from .database import engine, Base          # partner ki file
from . import models                        # partner ki file (tables register hoti hain)
from .responses import err
from .routers import system, auth, files, admin

Base.metadata.create_all(engine)            # tables banata hai
app = FastAPI(title='Secure Drive API')

@app.exception_handler(RequestValidationError)   # galat input: 422 ki jagah 400
async def on_validation(request, exc):
    details = [{'field': '.'.join(str(p) for p in e['loc'][1:]), 'msg': e['msg']}
               for e in exc.errors()]
    return err(400, 'Invalid input', details)

@app.exception_handler(StarletteHTTPException)   # 401, 403, 404
async def on_http(request, exc):
    return err(exc.status_code, str(exc.detail))

@app.exception_handler(Exception)                # crash: 500
async def on_crash(request, exc):
    return err(500, 'Internal server error')

for r in (system, auth, files, admin):
    app.include_router(r.router)