from fastapi import Depends, FastAPI, HTTPException, status, Request, Response
from middleware.AdvanceMiddleware import AdvancedMiddleware
from fastapi.middleware.cors import CORSMiddleware
import uuid

app=FastAPI()

# @app.middleware("http")
# async def request_id_logging(request: Request, call_next):
#     response=await call_next(request)
#     random_letters=''.join(random.choice(string.ascii_letters)for _ in range(10))
#     print(f'log{random_letters}')
#     response.headers["X-Request-ID"]=random_letters
#     return response


# @app.get("/")
# async def say_hi():
#     return 'Hello Youtube'


# for CONS sesurity middleware from frontend side
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Complete Authentication Middleware Example

@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Bearer "):
        return Response(
            content="Unauthorized",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    token = auth_header.split(" ")[1]

    if token != "secret-token":
        return Response(
            content="Invalid token",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    
    # Request Tracing Middleware (Request ID)
@app.middleware("http")
async def request_tracing_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())

    response = await call_next(request)

    response.headers["X-Request-ID"] = request_id
    print(f"Request ID: {request_id}")

    return response

    # Attach user info
    request.state.user = {"username": "admin"}

    response = await call_next(request)
    return response


# Summary Table
# Middleware Type	               Purpose
# Logging	                   Monitor requests & performance
# CORS	                       Allow browser access
# Authentication	           Global security
# Request Tracing	           Debugging & observability



#Add the advanced middleware to the app
app.add_middleware(AdvancedMiddleware)

@app.get("/")
async def main():
    return {"message": "Hello, World!"}