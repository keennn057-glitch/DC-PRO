reply = [True, True, True]

def request(id):
    print(f"p{id} requests critical section")
    
    for i in range(len(reply)):
        if i != id:
            print(f"p{i} replies OK")
            
    return True

def main():
    p = 1
    
    if request(p):
        print(f"P{p} enters critical section")
        print(f"P{p} exits critical section")
        
if __name__ == "__main__":
    main()