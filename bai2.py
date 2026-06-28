from fastapi import FastAPI

app = FastAPI(
    title="Library Status API",
    description="API quản lý trạng thái sách",
    version="1.0.0"
)

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]


@app.get("/books/available")
def available_books():
    result = []

    for book in books:
        if book["is_available"]:
            result.append(book)

    return {
        "total": len(result),
        "books": result
    }


@app.get("/books/borrowed")
def borrowed_books():
    result = []

    for book in books:
        if not book["is_available"]:
            result.append(book)

    return {
        "total": len(result),
        "books": result
    }
Hoặc ngắn hơn nữa (Pythonic)
@app.get("/books/available")
def available_books():
    return [book for book in books if book["is_available"]]


@app.get("/books/borrowed")
def borrowed_books():
    return [book for book in books if not book["is_available"]]