"""Async utility functions."""

import asyncio
from typing import List, Callable, Any


async def run_async(func: Callable, *args, **kwargs) -> Any:
    """Run function asynchronously."""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, lambda: func(*args, **kwargs))


async def gather_tasks(tasks: List) -> List[Any]:
    """Gather async tasks."""
    return await asyncio.gather(*tasks)

