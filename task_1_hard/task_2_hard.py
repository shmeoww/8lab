import asyncio
import time

async def task(name):
    print(f"{name} началась")
    await asyncio.sleep(2)
    print(f"{name} закончилась")
    return name

async def sequentially():
    start = time.time()
    t1 = await task("Задача 1")
    t2 = await task("Задача 2")
    print(f"Последовательно: {time.time() - start:.1f} сек")

async def parallel():
    start = time.time()
    t1 = asyncio.create_task(task("Задача A"))
    t2 = asyncio.create_task(task("Задача B"))
    await asyncio.gather(t1, t2)
    print(f"Параллельно: {time.time() - start:.1f} сек")

asyncio.run(sequentially())
asyncio.run(parallel())