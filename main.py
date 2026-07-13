from fastapi import FastAPI,HTTPException,status,Depends,Path,Query,Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder
from database import *
from model import *
from schema import *
from user_service import *
from sqlalchemy.orm import Session
from datetime import datetime

app = FastAPI()

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()

Base.metadata.create_all(bind= engine)

def create_response(
        status_code:int,
        message:str,
        error = None,
        data = None,
        path = ""
):
    return JSONResponse(
        status_code=status_code,
        content={
            "status_code":status_code,
            "message":message,
            "error":error,
            "data":data,
            "timestamp":datetime.now().isoformat(),
            "path":path
        }
    )

@app.exception_handler(RequestValidationError)

def request_vallidation_handler(request:Request,exc:RequestValidationError):
    return create_response(
        status_code=422,
        message="Loi du lieu vui long thu lai ",
        error=exc.errors(),
        path = request.url.path
    )

@app.exception_handler(HTTPException)

def http_exception_handler(request:Request,exc:HTTPException):
    return create_response(
        status_code=exc.status_code,
        message=exc.detail,
        path = request.url.path
    )

@app.exception_handler(Exception)

def exception_handler(request:Request,exc:Exception):
    print(f"[INTERNAL SERVER ERROR] Path: {request.url.path} | {str(exc)}")
    
    return create_response(
        status_code=500,
        message="Server gap loi vui long thu lai sau",
        path=request.url.path
    )


@app.get("/")

def check_health():
    return "API đang chạy"


@app.get("/books")

def show_all_books(request:Request,db:Session = Depends(get_db)):
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Lay thanh cong du lieu",
        data=jsonable_encoder(show_all(db)),
        path = request.url.path
    )

@app.get("/books/search")
def find_by_title(request:Request,book_title:str = Query(...),db:Session = Depends(get_db)):
    check = search_information(book_title,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay du lieu"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Lay thanh cong du lieu",
        data=jsonable_encoder(check),
        path = request.url.path
    )

@app.get("/books/sort")

def sorting_books(request:Request,kind_of_sort:str = Query(None),db:Session = Depends(get_db)):
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Lay thanh cong du lieu",
        data=jsonable_encoder(sort_information(kind_of_sort,db)),
        path = request.url.path
    )

@app.get("/books/{book_id}")

def get_book_by_id(request:Request,book_id:int = Path(...),db:Session = Depends(get_db)):
    check = show_through_id(book_id,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay du lieu"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Lay thanh cong du lieu",
        data=jsonable_encoder(check),
        path = request.url.path
    )

@app.post("/books")

def add_new_book(request:Request,new_book:CreateBooks,db:Session = Depends(get_db)):
    check = add_book(new_book,db)
    return create_response(
        status_code=status.HTTP_201_CREATED,
        message="Them thanh cong du lieu",
        data=jsonable_encoder(check),
        path = request.url.path
    )

@app.patch("/books/{book_id}")

def update_new_book(request:Request,new_book:UpdateColumns,book_id:int = Path(...),db:Session = Depends(get_db)):
    check = update_information(book_id,new_book,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay du lieu"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Cap nhat thanh cong du lieu",
        data=jsonable_encoder(check),
        path = request.url.path
    )

@app.delete("/books/{book_id}")

def remove_book(request:Request,book_id:int = Path(...),db:Session = Depends(get_db)):
    check = remove_information(book_id,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay du lieu"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Xoa thanh cong du lieu",
        data=jsonable_encoder(check),
        path = request.url.path
    )