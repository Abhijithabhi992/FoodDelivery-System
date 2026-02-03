import json
from channels.generic.websocket import AsyncWebsocketConsumer
import random

class TrackingConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()

        for i in range(20):
            await self.send(text_data=json.dumps({
                'lat': 10.0 + random.random(),
                'lng': 76.0 + random.random()
            }))
