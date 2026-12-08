from datetime import datetime

from fastapi import Depends, FastAPI
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import DateTime, Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker

DATABASE_URL = "sqlite:///./food_rescue.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class FoodPost(Base):
    """One listing of surplus food posted by a donor."""

    __tablename__ = "food_posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    donor_name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(200))
    quantity: Mapped[int] = mapped_column(Integer)
    location: Mapped[str] = mapped_column(String(200))
    expires_at: Mapped[datetime] = mapped_column(DateTime)
    status: Mapped[str] = mapped_column(String(20), default="available")


Base.metadata.create_all(engine)


class FoodPostIn(BaseModel):
    donor_name: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=200)
    quantity: int = Field(gt=0)
    location: str = Field(min_length=1, max_length=200)
    expires_at: datetime


class FoodPostOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    donor_name: str
    description: str
    quantity: int
    location: str
    expires_at: datetime
    status: str


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app = FastAPI(title="Food Rescue")


@app.get("/")
def root():
    return {"message": "Food Rescue API is running"}


@app.post("/food-posts", response_model=FoodPostOut, status_code=201)
def create_food_post(payload: FoodPostIn, db: Session = Depends(get_db)):
    post = FoodPost(**payload.model_dump())
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@app.get("/food-posts", response_model=list[FoodPostOut])
def list_available_food_posts(db: Session = Depends(get_db)):
    return db.scalars(select(FoodPost).where(FoodPost.status == "available")).all()
