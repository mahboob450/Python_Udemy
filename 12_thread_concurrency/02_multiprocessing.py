from multiprocessing import Process #A process is like a separate program running on your computer.
import time

def brew_chai(name):
    print(f"start of {name} chai brewing")
    time.sleep(3)
    print(f"end of {name} chai brewing")

if __name__=="__main__":
    chai_makers=[
        Process(target=brew_chai,args=(f"chai maker#{i+1}",))  #target=brew_chai ->  # This means → the process will run the function brew_chai. # (So every process will execute brew_chai(name).)                            
        for i in range(3)
    ] 
    # start all process
    for p in chai_makers:
        p.start()


    # wait for all to complete
    for p in chai_makers:
        p.join()       #.join()->wait here until this process finish

    print("all chai served")    