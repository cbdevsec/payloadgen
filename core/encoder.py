def xor_encrypt(data: str, key: int) -> str:
    return ''.join([chr(ord(c) ^ key) for c in data])

def base64_encode(data: str) -> str:
    import base64
    return base64.b64encode(data.encode()).decode()
