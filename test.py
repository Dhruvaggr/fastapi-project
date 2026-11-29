from fastapi import FastAPI
app = FastAPI();
@app.get('/')
def read_root():
    result = {"message":"New to FastAPI"}
    return result