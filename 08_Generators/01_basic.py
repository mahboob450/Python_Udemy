def serve_chai():
    yield "cup 1:Masala chai"
    yield "cup 2:Ginger chai"
    yield "cup 3:Elaichi chai"

stall=serve_chai()

for cup in stall:
    print(cup)
# To understand more about generator function go to GFG 