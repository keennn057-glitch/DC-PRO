import xmlrpc.client

remote_object = xmlrpc.client.ServerProxy(
    "http://localhost:8000/"
)

response_msg = remote_object.say_hello("KEN")

print(response_msg)