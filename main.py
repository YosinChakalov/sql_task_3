import asyncio
from database import DatabaseConfig
from logic import LibraryManager,Loan,Reader

async def main():
    db = DatabaseConfig(
        user='postgres',
        password='0022061612009',
        db_name='Library_manager'
    )
    await db.connect()
    await db.create_tables()
    
    manager = LibraryManager(db)


    while True:
        print('''
              
=== Library Manager ===
              
1. Добавить книгу
2. Показать все книги
3. Найти книгу
4. Зарегистрировать читателя
5. Показать всех читателей
6. Выдать книгу
7. Вернуть книгу
8. Показать активные выдачи
0. Выход
              
''')
        choice=int(input("choose one: "))
        if choice==1:
            title=input("enter book title: ")
            author=input("enter book's author: ")
            genre=input("enter book's genre: ")
            year=input("enter book's release date: ")
            copies=int(input("enter the amount of copies: "))
            await manager.add_book(title,author,genre,year,copies)
        elif choice==2:
            books = await manager.get_all_books()
            for i, book in enumerate(books, 1):
                print(f'''
=========================
                      
id      ---> {book['id']}
title   ---> {book['title']}
author  ---> {book['author']}
genre   ---> {book['genre']}
year    ---> {book['year']}
copies  ---> {book['copies']}

=========================
''')
        elif choice==3:
            search_name=input("Enter book's title: ")
            books = await manager.find_book(search_name)
            for i,book in enumerate(books,1):
                print(f'''
=========================
                      
id      ---> {book['id']}
title   ---> {book['title']}
author  ---> {book['author']}
genre   ---> {book['genre']}
year    ---> {book['year']}
copies  ---> {book['copies']}

=========================
''')
        elif choice==4:
            fullname=input("enter reader's fullname: ")
            phone=input("enter reader's phone: ")
            email=input("enter reader's email: ")
            await manager.add_reader(fullname,phone,email)
        
        elif choice==5:
            readers = await manager.get_all_readers()
            for i, reader in enumerate(readers, 1):
                print(f'''
=========================
                      
id          ---> {reader['id']}
full name   ---> {reader['fullname']}
phone       ---> {reader['phone']}
email       ---> {reader['email']}

=========================
''')
        
    

if __name__ == '__main__':
    asyncio.run(main())