# you are building simple app that register users.
# you want to separate concern : getting input validating it and saving it.

# task
# .write register_users() that calls:
# .get_input()
# validate_input()
# save_to_db()

def get_input():
    print("getting user input!")
def validate_input():
    print("validating user input")
def save_to_db():
    print("saved to database")
    

def register_users():
    get_input()
    validate_input()
    save_to_db()

register_users()
