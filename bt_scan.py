import asyncio
from bleak import BleakClient

address = "MAC adress"

async def run():
    async with BleakClient(address) as client:
        connected = await client.is_connected()
        print(f"isConnected?: {connected}")

        

asyncio.run(run())
