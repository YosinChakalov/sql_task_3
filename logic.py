import asyncio
from database import DatabaseConfig
import datetime

class Book:
    def __init__(self,title,author,genre,year,copies):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.copies = copies
    
    async def save(self,db:DatabaseConfig):
        try:
            async with db.pool.acquire() as conn:
                await conn.execute('''
                INSERT INTO books (title,author,genre,year,copies)
                VALUES ($1,$2,$3,$4,$5)
''',self.title,self.author,self.genre,int(self.year),int(self.copies))
                print('Book saved')
        except Exception as e:
            print("Error",e)


class Reader:
    def __init__(self,fullname,phone,email):
        self.fullname = fullname
        self.phone = phone
        self.email = email
    
    async def save(self,db:DatabaseConfig):
        try:
            async with db.pool.acquire() as conn:
                await conn.execute('''
                INSERT INTO readers (fullname,phone,email)
                VALUES ($1,$2,$3)
''', self.fullname,self.phone,self.email)
                print("Reader saved")
        except Exception as e:
            print("Error",e)


class Loan:
    def __init__(self,book_id,reader_id,issue_date,return_date,returned=False):
        self.book_id = book_id
        self.reader_id = reader_id
        self.issue_date = issue_date
        self.return_date = return_date
        self.returned = returned
    
    async def save(self,db:DatabaseConfig):
        date_i=datetime.datetime.strptime(self.issue_date,"%Y-%m-%d")
        date_r=datetime.datetime.strptime(self.issue_date,"%Y-%m-%d")
        try:
            async with db.pool.acquire() as conn:
                await conn.execute('''
                INSERT INTO loans (book_id,reader_id,issue_date,return_date)
                VALUES ($1,$2,$3,$4)
''', int(self.book_id),int(self.reader_id),date_i,date_r)
                print("Loan saved")
        except Exception as e:
            print("Erorr",e)

class LibraryManager:
    def __init__(self,db):
        self.db=db
    
    async def add_book(self,title,author,genre,year,copies):
        book=Book(title,author,genre,year,copies)
        await book.save(self.db)
    
    async def get_all_books(self):
        try:
            async with self.db.pool.acquire() as conn:
                shov=await conn.fetch('''
                SELECT * FROM books
''')
                return shov
        except Exception as e:
            print('Error',e)
    
    async def find_book(self,book_name):
        try:
            async with self.db.pool.acquire() as conn:
                shov=await conn.fetch('''
                SELECT * FROM books
                where title ilike $1
''',book_name)
                return shov
        except Exception as e:
            print("Error",e)

    async def add_reader(self,fullname,phone,email):
        reader=Reader(fullname,phone,email)
        await reader.save(self.db)
    
    async def get_all_readers(self):
        try:
            async with self.db.pool.acquire() as conn:
                shov=await conn.fetch('''
                SELECT * FROM readers
''')
                return shov
        except Exception as e:
            print('Error',e)