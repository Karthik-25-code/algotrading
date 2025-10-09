from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["algo_trader"]

def save_trade(trade):
    """Insert a single trade record into MongoDB."""
    db.trades.insert_one(trade)

def get_trades(symbol=None):
    """Fetch trades from MongoDB."""
    query = {}
    if symbol:
        query["Symbol"] = symbol
    return list(db.trades.find(query, {"_id":0}))
