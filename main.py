import sqlite3
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Integer,String, Float
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

#creating book-collection database using sqlite3

# db = sqlite3.connect('books-collection.db')
#
# cursor = db.cursor()
# cursor.execute("CREATE TABLE IF NOT EXISTS books \
#                 (id INTEGER PRIMARY KEY, \
#                 title varchar(250) NOT NULL UNIQUE, \
#                 author varchar(250) NOT NULL, \
#                 rating FLOAT NOT NULL)")
#
# cursor.execute("INSERT INTO books VALUES (1,'Harry Potter','J.K. Rowling','9.3')")
# db.commit()

#Creating new book collection database using flask , SQLAlchemy

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)
#create the app
app = Flask(__name__)
#configure the SQLite database, relative to the app instance folder
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///new-books-collection.db'
#intialize the app with the extension
db.init_app(app)

class Book(db.Model):
    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    title: Mapped[str] = mapped_column(String(250), nullable=False, unique=True)
    author: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)

    #this will allow each book object to be identified by its title when printed
    def __repr__(self):
        return f'<Book {self.title}>'

#create table schema in the database. Requires application context.
with app.app_context():
    db.create_all()

#create a new record
# with app.app_context():
#     new_book =Book(id=1, title='Harry Potter', author='J.K. Rowling', rating=9.3)
#     db.session.add(new_book)
#     db.session.commit()

#read all records
# with app.app_context():
#     result = db.session.execute(db.select(Book).order_by(Book.title))
#     print(result)
#     all_books = result.scalars()
#     print(all_books)

#read a particular record by query
# with app.app_context():
#     book = db.session.execute(db.select(Book).where(Book.title == "Harry Potter")).scalar()

#update a particular record by query
# with app.app_context():
#     book_to_update = db.session.execute(db.select(Book).where(Book.title == "Harry Potter")).scalar()
#     book_to_update.title = "Harry Potter and the Chamber of Secrets"
#     db.session.commit()

#delete a record by primary key
book_id = 1
with app.app_context():
    book_to_delete = db.session.execute(db.select(Book).where(Book.id == book_id)).scalar()
    #or book_to_delete = db.get_or_404(Book, book_id)
    db.session.delete(book_to_delete)
    db.session.commit()