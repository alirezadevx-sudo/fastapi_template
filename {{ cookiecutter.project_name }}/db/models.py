from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__="user"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, nullable=False)
    # rest of the code