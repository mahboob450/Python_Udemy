import asyncio

async def brew_cahi():
    print("Brwing chai...")
    await asyncio.sleep(2) # (async <-> await does not block main thread)
    print("chai is ready")

asyncio.run(brew_cahi())    