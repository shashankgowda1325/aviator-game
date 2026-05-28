import hashlib
import random

HOUSE_EDGE = 0.97

def generate_server_seed():
    return str(random.randint(1000000, 999999999))

def hash_seed(seed):
    return hashlib.sha256(seed.encode()).hexdigest()

def generate_crash_point(server_seed):

    hashed = hash_seed(server_seed)

    h = int(hashed[:13], 16)

    e = 2**52

    crash = (100 * e - h) / (e - h)

    crash = max(1, crash * HOUSE_EDGE)

    return round(crash / 100, 2), hashed