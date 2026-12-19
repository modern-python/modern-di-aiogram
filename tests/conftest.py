import sys
import sysconfig
import typing

import pytest
from aiogram import Bot, Dispatcher
from modern_di import Container

from modern_di_aiogram import setup_di
from tests.dependencies import Dependencies


# Valid token *format*; never used for network (no handler calls the bot).
_TOKEN = "123456:AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"  # noqa: S105


@pytest.fixture
async def bot() -> typing.AsyncIterator[Bot]:
    bot_ = Bot(token=_TOKEN)
    yield bot_
    await bot_.session.close()


@pytest.fixture
def dispatcher() -> Dispatcher:
    dispatcher_ = Dispatcher()
    setup_di(dispatcher_, container=Container(groups=[Dependencies]))
    return dispatcher_


@pytest.fixture(scope="session", autouse=True)
def _check_gil_after_tests() -> typing.Iterator[None]:
    yield
    assert (
        sys.version_info < (3, 13) or not sysconfig.get_config_var("Py_GIL_DISABLED") or not sys._is_gil_enabled()  # noqa: SLF001
    ), "GIL was enabled during the test session"
