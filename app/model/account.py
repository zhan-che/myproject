from typing import Optional

from sqlmodel import Field, SQLModel, select
from sqlmodel.ext.asyncio.session import AsyncSession


class Account(SQLModel, table=True):
    __tablename__ = "account"
    id: Optional[int] = Field(default=None, primary_key=True)
    nick: str
    password: str


class AccountRepository:
    def __init__(self, async_session: AsyncSession):
        self.async_session = async_session

    async def find_account_by_id(self, id: int) -> Optional[Account]:
        statement = select(Account).where(Account.id == id)
        result = await self.async_session.exec(statement)
        return result.first()

    async def list_accounts(self) -> list[Account]:
        results = await self.async_session.exec(select(Account))
        return results.all()

    async def save(self, account: Account) -> Account:
        self.async_session.add(account)
        await self.async_session.commit()
        await self.async_session.refresh(account)
        return account

    async def find_account_by_nick(self, nick: str) -> Optional[Account]:
        statement = select(Account).where(Account.nick == nick)
        result = await self.async_session.exec(statement)
        return result.first()
