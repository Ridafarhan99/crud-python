from fastapi import FastAPI, HTTPException, Depends

app = FastAPI(title='CRUD Operation')

@app.get('/rida')
def main():
    return {'message': 'Hello'}