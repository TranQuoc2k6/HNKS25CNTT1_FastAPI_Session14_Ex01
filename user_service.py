from model import *
from schema import *
from sqlalchemy.orm import Session

def show_all(db:Session):
    return db.query(Books).all()

def show_through_id(book_id:int,db:Session):
    check = db.query(Books).filter(Books.id==book_id).first()
    if check:
        return check
    return None

def add_book(new_book:CreateBooks,db:Session):
    totally_new = Books(
        title = new_book.title,
        author = new_book.author,
        category = new_book.category
    )
    db.add(totally_new)
    db.commit()
    db.refresh(totally_new)
    return totally_new

def update_information(book_id:int,new_book:UpdateColumns,db:Session):
    check = db.query(Books).filter(Books.id==book_id).first()
    if check:
        new_book_dict = new_book.model_dump(exclude_unset=True)
        for key,value in new_book_dict.items():
            setattr(check,key,value)
        db.commit()
        db.refresh(check)
        return check
    return None

def remove_information(book_id:int,db:Session):
    check = db.query(Books).filter(Books.id==book_id).first()
    if check:
        db.delete(check)
        db.commit()
        return check
    return None

def search_information(book_title:str,db:Session):
    check = db.query(Books).filter(Books.title.like(f"%{book_title}%")).all()
    if check:
        return check 
    return None

def sort_information(kind_of_sort:str,db:Session):
    if kind_of_sort is None:
        return db.query(Books).order_by(Books.category.desc()).all()
    return db.query(Books).order_by(Books.category.asc()).all()