from xmlrpc.server import SimpleXMLRPCServer

def say_hello(name):
    return "Hello " + name

server = SimpleXMLRPCServer(("localhost", 8000))

server.register_function(say_hello, "say_hello")

print("Server is running...")

server.serve_forever()