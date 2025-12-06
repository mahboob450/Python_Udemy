# you are building a ticket info system for a railway app.
#  based on seat type show its features

# task
# input "sleeper" , "AC", "first class"
# match using match-case
# unknown-> print "unknown seat type"
seat_type = input("Enter the seat type (sleeper, AC, first class): ").strip().lower()
match seat_type:
    case "sleeper":
        print("Sleeper class: Basic amenities, non-AC, economical.")
    case "ac":
        print("AC class: Air-conditioned, comfortable seating, mid-range price.")
    case "first class":
        print("First Class: Premium amenities, spacious seating, high price.")
    case _:
        print("Unknown seat type. Please choose from sleeper, AC, or first class.")
        
    


