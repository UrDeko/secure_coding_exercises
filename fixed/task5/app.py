from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# 16-byte (128-bit) key for AES-128-GCM; generate randomly in production
KEY = get_random_bytes(16)
TAG_LEN = 16


def encrypt(pt: bytes, aad: bytes = b""):
    # Validate input types
    if not isinstance(pt, (bytes, bytearray)) or not isinstance(aad, (bytes, bytearray)):
        raise TypeError("pt and aad must be bytes-like")

    # Create a new GCM cipher instance with a fresh random nonce per encryption
    cipher = AES.new(KEY, AES.MODE_GCM)

    # Bind optional Associated Authenticated Data (AAD) without encrypting it
    if aad:
        cipher.update(bytes(aad))

    # Encrypt plaintext (GCM is a stream-like mode; no manual PKCS#7 padding needed)
    # and compute the 16-byte authentication tag
    ct, tag = cipher.encrypt_and_digest(bytes(pt))

    # Return (key, nonce, tag + ct) to match the expected 3-tuple signature
    return KEY, cipher.nonce, tag + ct


def decrypt(key, nonce, ct, aad: bytes = b""):
    # Reject missing key/nonce or truncated data shorter than the GCM tag
    if key is None or nonce is None or ct is None or len(ct) < TAG_LEN:
        raise ValueError("Invalid key, nonce, or ciphertext")

    # Split the prepended authentication tag from the encrypted payload
    tag = bytes(ct[:TAG_LEN])
    payload = bytes(ct[TAG_LEN:])

    # Recreate GCM cipher using the original key and nonce
    cipher = AES.new(bytes(key), AES.MODE_GCM, nonce=bytes(nonce))

    # Supply the exact same AAD used during encryption
    if aad:
        cipher.update(bytes(aad))

    # Verify tag + AAD + ciphertext before returning plaintext; raises ValueError if tampered
    return cipher.decrypt_and_verify(payload, tag)