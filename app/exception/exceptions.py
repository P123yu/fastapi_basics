from fastapi import Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

# Map HTTP status codes to standard string codes
STATUS_CODE_MAP = {
    400: "bad_request",
    401: "unauthorized",
    403: "forbidden",
    404: "not_found",
    405: "method_not_allowed",
    422: "validation_failed",
}

async def validation_exception_handler(_request: Request, exc: RequestValidationError):
    errors = []
    for err in exc.errors():
        # Clean the field path by stripping out the root parameter type (query, body, header, path)
        loc = err["loc"]
        if len(loc) > 1 and loc[0] in ("query", "body", "header", "path"):
            field_name = ".".join(str(x) for x in loc[1:])
        else:
            field_name = ".".join(str(x) for x in loc)
            
        errors.append({
            field_name or "request": err["msg"]
        })
        
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": "validation_failed",
            "message": "The request parameters or body are invalid.",
            "details": errors
        }
    )

async def http_exception_handler(_request: Request, exc: StarletteHTTPException):
    error_code = STATUS_CODE_MAP.get(exc.status_code, "http_error")
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": error_code,
            "message": exc.detail
        }
    )
