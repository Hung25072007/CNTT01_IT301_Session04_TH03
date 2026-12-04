SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"]
]

def make_parcels():
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    if text == "":
        return ""

    char = text[0]

    if char == " " or char == "-":
        return clean(text[1:])

    return char.upper() + clean(text[1:])


def luhn_sum(digits, double):
    if digits == "":
        return 0

    number = int(digits[-1])

    if double:
        number *= 2
        if number > 9:
            number -= 9

    return number + luhn_sum(digits[:-1], not double)

def check_digit(body):
    total = luhn_sum(body, True)
    return str((10 - total % 10) % 10)

def normalize(text):
    code = clean(text)

    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return code

def is_valid(code):
    """Kiểm tra chữ số Luhn của mã vận đơn."""
    return luhn_sum(code[2:], False) % 10 == 0

def invalid_codes(codes):
    if codes == []:
        return []

    code = codes[0].strip()

    try:
        normalized = normalize(code)
        valid = is_valid(normalized)
    except ValueError:
        valid = False

    result = invalid_codes(codes[1:])

    if not valid:
        return [code] + result

    return result

def receive(parcels, code_text, name):
    code = normalize(code_text)

    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError(f"Mã {code} đã được nhận")

    if not name.strip():
        raise ValueError("Người nhận không được để trống")

    parcel = [code, name.strip()]
    parcels.append(parcel)

    return parcel
