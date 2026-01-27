
from pymongo.mongo_client import MongoClient

uri = "mongodb+srv://<db_username>:<db_password>@rag.4vijqpa.mongodb.net/?appName=rag"

# Create a new client and connect to the server
client = MongoClient(uri)

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)