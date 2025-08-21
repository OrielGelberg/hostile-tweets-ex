import os
import logging
import os
from contextlib import asynccontextmanager
import asyncio
import logging
from fastapi import FastAPI, HTTPException, status
import json

from fetcher import DataLoader



MONGO_USER = os.getenv("MONGO_USER", "IRGC")
MONGO_PASSWORD = os.getenv("MONGO_PASSWORD", "iraniraniran")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "IranMalDB")
MONGO_COLLECTION_NAME = os.getenv("MONGO_COLLECTION_NAME", "tweets")


MONGO_URI = f"mongodb+srv://{MONGO_USER}:{MONGO_PASSWORD}@{MONGO_DB_NAME}.gurutam.mongodb.net/?authSource=admin"


data_loader = DataLoader(mongo_uri=MONGO_URI, db_name=MONGO_DB_NAME, collection_name=MONGO_COLLECTION_NAME)


import asyncio

async def check():
    await data_loader.connect()
    items = await data_loader.get_all_data()
    print(items)
asyncio.run(check())