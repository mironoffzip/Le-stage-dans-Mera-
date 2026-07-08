import asyncio
import json
import random
import websockets

async def echo(websocket):
    async for _ in websocket:
        pass

async def sender(websocket):
    while True:
        for chart_id in ("sensor_1", "sensor_2"):
            data = [round(random.uniform(10, 30), 1) for _ in range(3)]
            message = json.dumps({"chartId": chart_id, "data": data})
            await websocket.send(message)
            print(f"Отправлено: {message}")
        await asyncio.sleep(0.1)

async def handler(websocket):
    consumer_task = asyncio.create_task(echo(websocket))
    producer_task = asyncio.create_task(sender(websocket))
    done, pending = await asyncio.wait(
        [consumer_task, producer_task],
        return_when=asyncio.FIRST_COMPLETED,
    )
    for task in pending:
        task.cancel()

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Сервер запущен на ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
