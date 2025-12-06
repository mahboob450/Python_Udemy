# What is cls?
# cls stands for class (just like self stands for instance).
# It is used inside class methods to refer to the class itself, not an object (instance).
# You usually see it with the @classmethod decorator.
class chaiorder:
    def __init__(self, tea_type, sweetness, size):
        self.tea_type = tea_type
        self.sweetness = sweetness
        self.size = size

    @classmethod
    def from_dict(cls, order_data):
        return cls(
            order_data["tea_type"],
            order_data["sweetness"],   # fixed spelling
            order_data["size"]
        )

    @classmethod
    def from_string(cls, order_string):
        tea_type, sweetness, size = order_string.split("-")
        return cls(tea_type, sweetness, size)


class chaiutils:
    @staticmethod
    def is_valid_size(size):
        return size in ["small", "medium", "large"]

print(chaiutils.is_valid_size("medium"))
# ✅ Creating objects using different constructors
order1 = chaiorder.from_dict({"tea_type": "masala", "sweetness": "medium", "size": "large"})
order2 = chaiorder.from_string("ginger-low-small")
order3 = chaiorder("green", "low", "medium")   # direct init

print(order1.__dict__)
print(order2.__dict__)
print(order3.__dict__)

print(chaiutils.is_valid_size("medium"))  # True
print(chaiutils.is_valid_size("larger"))  # False

