import threading #Imports Python’s threading module, which lets us create and manage threads (small units of work that can run at the same time).

counter=0
lock=threading.Lock()
# A lock is like a key to control access.
# Only one thread at a time can hold the lock.
# This prevents multiple threads from changing counter at the same time (which would cause wrong results).

def increament():
    global counter
    for _ in range(10000):
        with lock: #with lock: → means “only one thread can enter this block at a time”
            counter+=1

# Each thread will run the function increament.
threads=[threading.Thread(target=increament) for _ in range(10)] #Creates a list of 10 threads.Each thread will run the function increament

[t.start() for t in threads]    #Starts all 10 threads.
# Now they run concurrently, all trying to increment the counter.         
[t.join() for t in threads] #Waits for all threads to finish before moving on.

# Without join(), the program might print the counter before all threads finish.   

print(f"final counter:{counter}")  
#  lock ensure only one thread modify shared data at a time without lock you may get incorect result due to raise condition
