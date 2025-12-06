def update_order():
    chai_type="Elaichi"

    def kitchen():
        nonlocal chai_type #nonlocal Python ka ek keyword hai jo inner function ko allow karta hai ki wo enclosing (outer) function ke variable ko modify kar sake.
        chai_type="keser"
    kitchen()
    print("after kitchen update", chai_type)

update_order()        