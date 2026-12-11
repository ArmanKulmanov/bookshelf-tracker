from pathlib import Path

main_code = (
    "from pathlib import Path\n"
    "from fastapi import Depends, FastAPI, HTTPException, Request, status\n"
    "from fastapi.responses import HTMLResponse\n"
    "from sqlalchemy.orm import Session\n"
    "from app.database import get_db\n"
    "from app.models import Book\n"
    "from app.schemas import BookCreate, BookOut, BookUpdate\n\n"
    "app = FastAPI(\n"
    '    title="BookShelf Tracker",\n'
    '    version="0.1.0",\n'
    '    description="\\u0412\\u0435\\u0431-\\u043f\\u0440\\u0438\\u043b\\u043e\\u0436\\u0435\\u043d\\u0438\\u0435 \\u0438 REST API \\u043d\\u0430 FastAPI \\u0434\\u043b\\u044f \\u0443\\u0447\\u0451\\u0442\\u0430 \\u043a\\u043d\\u0438\\u0433, \\u0441\\u0442\\u0430\\u0442\\u0443\\u0441\\u043e\\u0432 \\u0447\\u0442\\u0435\\u043d\\u0438\\u044f \\u0438 \\u0437\\u0430\\u043c\\u0435\\u0442\\u043e\\u043a.",\n'
    ")\n\n"
    'TEMPLATE_PATH = Path(__file__).resolve().parent / "templates" / "index.html"\n\n'
    '@app.get("/", response_class=HTMLResponse, include_in_schema=False)\n'
    "def index(request: Request):\n"
    '    return HTMLResponse(content=TEMPLATE_PATH.read_text(encoding="utf-8"))\n\n'
    '@app.get("/health", summary="\\u041f\\u0440\\u043e\\u0432\\u0435\\u0440\\u043a\\u0430 \\u0441\\u043e\\u0441\\u0442\\u043e\\u044f\\u043d\\u0438\\u044f \\u0441\\u0435\\u0440\\u0432\\u0438\\u0441\\u0430")\n'
    "def healthcheck():\n"
    '    return {"status": "ok"}\n\n'
    '@app.post("/books", response_model=BookOut, status_code=status.HTTP_201_CREATED, summary="\\u0414\\u043e\\u0431\\u0430\\u0432\\u0438\\u0442\\u044c \\u043a\\u043d\\u0438\\u0433\\u0443")\n'
    "def create_book(payload: BookCreate, db: Session = Depends(get_db)):\n"
    "    book = Book(**payload.model_dump())\n"
    "    db.add(book)\n"
    "    db.commit()\n"
    "    db.refresh(book)\n"
    "    return book\n\n"
    '@app.get("/books", response_model=list[BookOut], summary="\\u0421\\u043f\\u0438\\u0441\\u043e\\u043a \\u0432\\u0441\\u0435\\u0445 \\u043a\\u043d\\u0438\\u0433")\n'
    "def list_books(db: Session = Depends(get_db)):\n"
    "    return db.query(Book).order_by(Book.id).all()\n\n"
    '@app.get("/books/{book_id}", response_model=BookOut, summary="\\u041f\\u043e\\u043b\\u0443\\u0447\\u0438\\u0442\\u044c \\u043a\\u043d\\u0438\\u0433\\u0443 \\u043f\\u043e ID")\n'
    "def get_book(book_id: int, db: Session = Depends(get_db)):\n"
    "    book = db.query(Book).filter(Book.id == book_id).first()\n"
    "    if not book:\n"
    '        raise HTTPException(status_code=404, detail="\\u041a\\u043d\\u0438\\u0433\\u0430 \\u043d\\u0435 \\u043d\\u0430\\u0439\\u0434\\u0435\\u043d\\u0430")\n'
    "    return book\n\n"
    '@app.put("/books/{book_id}", response_model=BookOut, summary="\\u041e\\u0431\\u043d\\u043e\\u0432\\u0438\\u0442\\u044c \\u043a\\u043d\\u0438\\u0433\\u0443")\n'
    "def update_book(book_id: int, payload: BookUpdate, db: Session = Depends(get_db)):\n"
    "    book = db.query(Book).filter(Book.id == book_id).first()\n"
    "    if not book:\n"
    '        raise HTTPException(status_code=404, detail="\\u041a\\u043d\\u0438\\u0433\\u0430 \\u043d\\u0435 \\u043d\\u0430\\u0439\\u0434\\u0435\\u043d\\u0430")\n'
    "    for field, value in payload.model_dump().items():\n"
    "        setattr(book, field, value)\n"
    "    db.commit()\n"
    "    db.refresh(book)\n"
    "    return book\n\n"
    '@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT, summary="\\u0423\\u0434\\u0430\\u043b\\u0438\\u0442\\u044c \\u043a\\u043d\\u0438\\u0433\\u0443")\n'
    "def delete_book(book_id: int, db: Session = Depends(get_db)):\n"
    "    book = db.query(Book).filter(Book.id == book_id).first()\n"
    "    if not book:\n"
    '        raise HTTPException(status_code=404, detail="\\u041a\\u043d\\u0438\\u0433\\u0430 \\u043d\\u0435 \\u043d\\u0430\\u0439\\u0434\\u0435\\u043d\\u0430")\n'
    "    db.delete(book)\n"
    "    db.commit()\n"
    "    return None\n"
)

Path("app/main.py").write_text(main_code, encoding="utf-8")
print("app/main.py updated")
