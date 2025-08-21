import logging
from typing import Any, Dict, List, Optional

from pymongo import AsyncMongoClient
from pymongo.collection import Collection
from pymongo.database import Database
from pymongo.errors import DuplicateKeyError, PyMongoError


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)



class DataLoader:
    def __init__(self, mongo_uri: str, db_name: str, collection_name: str):
        self.mongo_uri = mongo_uri
        self.db_name = db_name
        self.collection_name = collection_name


    async def connect(self):
        """Creates an asynchronous connection to MongoDB and sets up indexes if needed."""
        try:
            self.client = AsyncMongoClient(
                self.mongo_uri, serverSelectionTimeoutMS=5000
            )
            await self.client.admin.command("ping")
            self.db = self.client[self.db_name]
            self.collection = self.db[self.collection_name]
            print("Connected to MongoDB successfully.")
            logger.info("Successfully connected to MongoDB.")
            await self._setup_indexes()
        except PyMongoError as e:
            logger.error(f"DATABASE CONNECTION FAILED: {e}")
            print("Failed to connect to MongoDB.")
            self.client = None
            self.db = None
            self.collection = None





    async def _setup_indexes(self):
        """Creates a unique index on the 'ID' field to prevent duplicates."""
        if self.collection is not None:
            try:
                await self.collection.create_index("ID", unique=True)
                logger.info("Unique index on 'ID' field ensured.")
            except PyMongoError as e:
                 logger.error(f"Failed to create index: {e}")


    def disconnect(self):
        if self.client is not None:
            self.client.close()
            logger.info("Disconnected from MongoDB.")




    async def get_all_data(self) -> List[Dict[str, Any]]:
        """Retrieves all documents. Raises RuntimeError if not connected."""
        if self.collection is None:
            raise RuntimeError("Database connection is not available.")

        try:
            items: List[Dict[str, Any]] = []
            async for item in self.collection.find({}):
                item["_id"] = str(item["_id"])
                items.append(item)
            logger.info(f"Retrieved {len(items)} twessts from database.")
            return items
        except PyMongoError as e:
            logger.error(f"Error retrieving all data: {e}")
            raise RuntimeError(f"Database operation failed: {e}")
