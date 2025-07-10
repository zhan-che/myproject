import pytest

from app.model.account import AccountRepository


@pytest.mark.asyncio
async def test_find_accounts(account_repo: AccountRepository):
    accounts = await account_repo.list_accounts()
    print(accounts)


@pytest.mark.asyncio
async def test_find_by_nick(account_repo: AccountRepository):
    account = await account_repo.find_account_by_nick("xuyuan")
    print(account)


@pytest.mark.asyncio
async def test_find_by_id(account_repo: AccountRepository):
    account = await account_repo.find_account_by_id(2)
    print(account)
