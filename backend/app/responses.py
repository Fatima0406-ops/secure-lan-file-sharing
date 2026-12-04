from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

# success: {success: true, data, error: null}
def ok(data=None, status=200):
    body = {'success': True, 'data': data, 'error': None}
    return JSONResponse(status_code=status, content=jsonable_encoder(body))

# failure: error ke andar code, message, details
def err(status, message, details=None):
    body = {'success': False, 'data': None,
            'error': {'code': status, 'message': message, 'details': details}}
    return JSONResponse(status_code=status, content=jsonable_encoder(body))