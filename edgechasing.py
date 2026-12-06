wait = [
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 0]
]

def chase(start, current, seen):
    for next_process in range(3):
        
        if wait[current][next_process] == 1:
            
            print(
                f"Probe: P{start} -> P{current} -> P{next_process}"
            )
            
            if next_process == start:
                return True
            
            if not seen[next_process]:
                seen[next_process] = True
                
                if chase(start, next_process, seen):
                    return True
                
    return False

def main():
    seen = [False] * 3
    seen[0] = True
    
    if chase(0, 0, seen):
        print("Deadlock detected: cycle found")
    else:
        print("No deadlock detected")
        
if __name__ == "__main__":
    main()                 