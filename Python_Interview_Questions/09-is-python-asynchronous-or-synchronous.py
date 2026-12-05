import asyncio
import time


# python code default run synchronous

# def task(name):
#     print(f"starting {name}")
#     time.sleep(2)
#     print(f"finished {name}")
#
# task("case1")
# task("case2")

async def task(name):
    print(f"starting {name}")
    await asyncio.sleep(2)
    print(f"finished {name}")

async def main():
    await asyncio.gather(task("case1"), task("case2"))

asyncio.run(main())