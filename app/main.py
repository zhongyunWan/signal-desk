from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Link
from .schemas import LinkCreate, LinkOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Signal Desk")


@app.post("/links", response_model=LinkOut, status_code=201)
def create_link(payload: LinkCreate, db: Session = Depends(get_db)):
    link = Link(
        url=str(payload.url),
        title=payload.title,
        description=payload.description,
    )
    db.add(link)
    db.commit()
    db.refresh(link)
    return link


@app.get("/links", response_model=list[LinkOut])
def list_links(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return db.query(Link).order_by(Link.created_at.desc()).offset(skip).limit(limit).all()


@app.get("/links/{link_id}", response_model=LinkOut)
def get_link(link_id: int, db: Session = Depends(get_db)):
    link = db.query(Link).get(link_id)
    if not link:
        raise HTTPException(404, "Link not found")
    return link


@app.delete("/links/{link_id}", status_code=204)
def delete_link(link_id: int, db: Session = Depends(get_db)):
    link = db.query(Link).get(link_id)
    if not link:
        raise HTTPException(404, "Link not found")
    db.delete(link)
    db.commit()
