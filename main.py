

from fastapi import FastAPI, Depends, HTTPException
from typing import Annotated
from query_params import QueryParams
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from exceptions import validation_exception_handler, http_exception_handler

app = FastAPI()
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)

Commons = Annotated[QueryParams, Depends()]

@app.get('/')
def read_root(query: Commons):
    return query

@app.get('/items/{item_id}')
def read_item(item_id: int):
    if item_id > 100:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id}




#======================== fifth
# (1. RequestValidationError Handler (validation_exception_handler) and
#  2. HTTPException Handler (http_exception_handler))=========================

# from fastapi import FastAPI, Depends, HTTPException
# from typing import Annotated
# from query_params import QueryParams
# from fastapi.exceptions import RequestValidationError
# from starlette.exceptions import HTTPException as StarletteHTTPException
# from exceptions import validation_exception_handler, http_exception_handler

# app = FastAPI()
# app.add_exception_handler(RequestValidationError, validation_exception_handler)
# app.add_exception_handler(StarletteHTTPException, http_exception_handler)

# Commons = Annotated[QueryParams, Depends()]

# @app.get('/')
# def read_root(query: Commons):
#     return query

# @app.get('/items/{item_id}')
# def read_item(item_id: int):
#     if item_id > 100:
#         raise HTTPException(status_code=404, detail="Item not found")
#     return {"item_id": item_id}



#======================= fourth =========================


# from fastapi import FastAPI, Depends
# from typing import Annotated
# from query_params import QueryParams
# from fastapi.exceptions import RequestValidationError
# from exceptions import validation_exception_handler

# app = FastAPI()
# app.add_exception_handler(RequestValidationError, validation_exception_handler)

# Commons = Annotated[QueryParams, Depends()]

# @app.get('/')
# def read_root(query: Commons):
#     return query

 # ======================= third =========================

# from fastapi import FastAPI,Depends,Request,status
# from typing import Annotated
# from query_params import QueryParams
# from fastapi.exceptions import RequestValidationError
# from fastapi.responses import JSONResponse

# app = FastAPI()

# Commons = Annotated[QueryParams, Depends()]

# @app.get('/')
# def read_root(query:Commons):
#     return query

# @app.exception_handler(RequestValidationError)
# async def validation_exception_handler(_request: Request, exc: RequestValidationError):
#     errors = []
#     for err in exc.errors():
#         # Clean the field path by stripping out the root parameter type (query, body, header, path)
#         loc = err["loc"]
#         if len(loc) > 1 and loc[0] in ("query", "body", "header", "path"):
#             field_name = ".".join(str(x) for x in loc[1:])
#         else:
#             field_name = ".".join(str(x) for x in loc)
            
#         errors.append({
#             field_name or "request": err["msg"]
#         })
        
#     return JSONResponse(
#         status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
#         content={
#             "error": "validation_failed",
#             "message": "The request parameters or body are invalid.",
#             "details": errors
#         }
#     )



# ====================== second =============================


# from fastapi import FastAPI,Depends
# from typing import Annotated
# from query_params import QueryParams

# app = FastAPI()

# Commons = Annotated[QueryParams, Depends()]

# @app.get('/')
# def read_root(query:Commons):
#     return query

# # http://127.0.0.1:8000/?page=20
# # {"page":20,"limit":10,"search":null,"filter":null}

# # http://127.0.0.1:8000/?page=20&search=kane
# # {"page":20,"limit":10,"search":"kane","filter":null}


# # for http://127.0.0.1:8000/?page=%22abc%22&search=kane
# # we are geeting weired error and not working as expected
# # {
# #   "detail": [
# #     {
# #       "type": "int_parsing",
# #       "loc": [
# #         "query",
# #         "page"
# #       ],
# #       "msg": "Input should be a valid integer, unable to parse string as an integer",
# #       "input": "\"abc\""
# #     }
# #   ]
# # }


# ====================== first ===========================================


# from fastapi import FastAPI, Request

# app = FastAPI()

# @app.get('/')
# def read_root():
#     return {'Hello': 'World'}


# # # ?:&  query params 
# # @app.get('/about')
# # def about(request:Request):
# #     user_query = request.query_params.get('user_query')
# #     return {'user_query': user_query}


# @app.get('/about')
# def about(request: Request):
#     user_query = request.query_params.get('user_query')
    
#     # Remove surrounding literal quotes if they exist
#     if user_query:
#         user_query = user_query.strip('"\'')
     
#     return {'user_query': user_query}   #  for http://127.0.0.1:8000/about?user_query=%22hello%22



# @app.get('/{name}')
# def hello_name(name: str):
#     return {'Hello': name}

