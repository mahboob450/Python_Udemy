def serve_chai(flavor):
    try:
        print(f"preparing {flavor} chai")
        if flavor=="unknown":
            raise ValueError("we don't know that flavor")
    except ValueError as e:
        print("error:",e)
    else:
        print(f"{flavor} chai is served")
    finally:  # finally always printed
        print("Next customer please")        

serve_chai("masala")
serve_chai("unknown")
