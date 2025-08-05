from sqlalchemy.sql.expression import text
from sqlmodel import Session, select  # 新增Session导入

from app.infra.db import engine
from app.model.account import Account


def test_db_connection():
    with Session(engine) as session:  # 现在Session已导入
        statement = select(Account).where(Account.id == 1)
        result = session.exec(statement)
        print(result.first())