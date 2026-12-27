from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import sys
current_dir = os.path.dirname(os.path.abspath(__file__))
source_dir = os.path.join(current_dir,"../")
sys.path.insert(1,source_dir)
import DBHandler

SQLITE_PATH = "../../dataset/bdd/projet.db"
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:3000",
        "http://localhost:3000",
    ],
    allow_credentials=False,  # mettez True uniquement avec des origines explicites (jamais "*")
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    dbh = DBHandler.DBHandler(SQLITE_PATH)
    dbh.connect()
    try:
        res = dbh.query("SELECT * FROM ALL_URL;")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    
    dbh.disconnect()
    return res