from fastapi import FastAPI
import uvicorn



app = FastAPI()


@app.get('/')
def get_success():
    return {"success" : True}




if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)