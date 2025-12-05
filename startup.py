from fastapi import FastAPI, Request
from models import IMDB
from orm_sessionmaker import SessionMakerforORM     


app = FastAPI() 
session = SessionMakerforORM().get_session()

@app.put("/insert-data/")
async def insert_data(request: Request):
    payload = await request.json()
    session_obj = session()
    for rec in payload:
        session_obj.add(IMDB(
            _id = rec['_id']['$oid'],
            popularity = rec.get('99popularity'),
            director = rec.get('director'), 
            genre = str(rec.get('genre')),
            imdb_score = rec.get('imdb_score'),
            name = rec.get('name'),
            award_win = rec.get('award_win'),
            runtime_minutes = rec.get('runtime_minutes')
        ))
        session_obj.commit()
    session_obj.close()

    return {"status": "Data inserted successfully"}

@app.get("/get-data/{_id}")
def get_data(_id: int):
    session_obj = session()
    result = session_obj.query(IMDB).filter_by(imdb_id=_id).all()
    session_obj.close()
    return result

@app.post("/update-data/{_id}")
async def update_data(_id: int, request: Request):
    payload = await request.json()
    session_obj = session()
    record = session_obj.query(IMDB).filter_by(imdb_id=_id).first()
    record.director = payload['director']
    session_obj.commit()
    session_obj.close()
    return {"status": "Record updated successfully"}

@app.delete("/delete-data/{_id}")
def delete_data(_id:int):
    session_obj = session()
    result = session_obj.query(IMDB).filter_by(imdb_id=_id).firs()
    session_obj.delete(result)
    session_obj.commit()
    session_obj.close()
    return {"status": "Record deleted successfully"}




