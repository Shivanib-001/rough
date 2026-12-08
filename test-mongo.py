from pymongo import MongoClient
uri = "mongodb+srv://test:<db_password>@cluster0.lfdz4rz.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)
