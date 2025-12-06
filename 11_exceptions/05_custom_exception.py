def brew_chai(flavor):
    if flavor not in ["masala","ginger","elaichai"]:
        raise ValueError("unsupported chai flavour")
    print(f"brewing {flavor} chai...")

brew_chai("mint")
