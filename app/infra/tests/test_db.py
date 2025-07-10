from sqlalchemy.sql.expression import text
from sqlmodel import Session, select

from app.infra.db import engine
from app.model.account import Account


def test_db_connection():
    with Session(engine) as session:
        statement = select(Account).where(Account.id == 1)
        result = session.exec(statement)
        print(result.first())
