from fastapi import FastAPI, Request

app = FastAPI()

@app.get('/')
def read_root():
    return {'Hello': 'World'}


# # ?:&  query params 
# @app.get('/about')
# def about(request:Request):
#     user_query = request.query_params.get('user_query')
#     return {'user_query': user_query}


@app.get('/about')
def about(request: Request):
    user_query = request.query_params.get('user_query')
    
    # Remove surrounding literal quotes if they exist
    if user_query:
        user_query = user_query.strip('"\'')
     
    return {'user_query': user_query}   #  for http://127.0.0.1:8000/about?user_query=%22hello%22



@app.get('/{name}')
def hello_name(name: str):
    return {'Hello': name}

