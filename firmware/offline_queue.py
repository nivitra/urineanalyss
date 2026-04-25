import asyncio
import aiosqlite
import json

class OfflineQueue:
    def __init__(self, db_path="offline_queue.db"):
        self.db_path = db_path

    async def setup(self):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "CREATE TABLE IF NOT EXISTS queue (id INTEGER PRIMARY KEY, payload TEXT)"
            )
            await db.commit()

    async def enqueue(self, payload):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "INSERT INTO queue (payload) VALUES (?)", (json.dumps(payload),)
            )
            await db.commit()

    async def dequeue(self):
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute("SELECT id, payload FROM queue ORDER BY id ASC LIMIT 1") as cursor:
                row = await cursor.fetchone()
                if row:
                    await db.execute("DELETE FROM queue WHERE id = ?", (row[0],))
                    await db.commit()
                    return json.loads(row[1])
                return None

    async def drain_loop(self, api_client):
        while True:
            payload = await self.dequeue()
            if payload:
                try:
                    await api_client.send(payload)
                except Exception as e:
                    # if fails, re-enqueue
                    await self.enqueue(payload)
                    await asyncio.sleep(5)
            else:
                await asyncio.sleep(1)

class DummyAPIClient:
    async def send(self, payload):
        print(f"Sending payload: {payload}")
        return True

async def main():
    q = OfflineQueue()
    await q.setup()
    await q.enqueue({"test": "data"})
    client = DummyAPIClient()
    asyncio.create_task(q.drain_loop(client))
    await asyncio.sleep(2)

if __name__ == "__main__":
    asyncio.run(main())
