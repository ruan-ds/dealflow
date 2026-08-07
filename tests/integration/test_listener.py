import asyncio

from dealflow.scraper.listener import start_listener


def test_listener():
    asyncio.run(start_listener())