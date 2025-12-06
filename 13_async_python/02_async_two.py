import asyncio
import time
async def brew(name):
    print(f"Brewing {name}...")
    await asyncio.sleep(2)  # wait in non blocking fashion
    #time.sleep(3)
    print(f"{name} is ready")

async def main():
    await asyncio.gather(
        brew("Masala chai"),
        brew("Green chai"),
        brew("ginger chai")

    )    

asyncio.run(main())