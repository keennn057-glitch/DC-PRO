import xmlrpc.client

client = xmlrpc.client.ServerProxy("http://127.0.0.1:8000")

print(client.send_message("MCA Student","kush"))
print(client.send_message("PU","FITC"))

print("\n chat messages")
for msg in client.get_messages():
    print(msg)