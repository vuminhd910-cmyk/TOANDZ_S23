import random
import string

def generate_assignment_code():
    chars = string.ascii_uppercase + string.digits
    suffix = ''.join(random.choices(chars, k=4))
    return f"PY-{suffix}" 