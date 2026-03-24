def generate_formats(num):
    num = num.replace(" ", "")

    local = num.replace("+27", "0")
    e164 = num if num.startswith("+27") else num.replace("0", "+27", 1)
    intl = e164.replace("+", "")

    return list(set([
        num,
        local,
        e164,
        intl,
        f"{local[:3]} {local[3:6]} {local[6:]}"
    ]))
