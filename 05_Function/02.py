# you are creating a monthly report for a cafe's sales.
# instead of putting all logic in one place break it down.
# write a function generate_report() that calls:
# .fetch_sales()
# .filter_valid_orders()
# .summarize_data()
def fetch_sales():
    print("all details about sales!")

    
def  filter_valid_orders():
    print("Valid orders")  

def  summarize_data():
    print("data ")  

def generate_report():

    fetch_sales()
    filter_valid_orders()
    summarize_data()

generate_report()