from fastapi import FastAPI
from routes1 import base1
from routes1 import data1
app = FastAPI()
app.include_router(base1.base_router)
app.include_router(data1.data_router)
