class chaiutilis:
    @staticmethod
    def clean_ingredients(text): # this method is allowed to be used without creating object must use decorator @staticmethod
        return [item.strip() for item in text.split(",")]


raw=" water , milk , ginger , honey "

cleaned=chaiutilis.clean_ingredients(raw)
print(cleaned)