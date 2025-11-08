import re
from functools import wraps

def validate_args_count(expected_count, message=None):
    """Decorator to validate the number of arguments"""
    def decorator(func):
        @wraps(func)
        def wrapper(args):
            if len(args) != expected_count:
                default_message = f"Expected {expected_count} arguments, got {len(args)}."
                error_msg = f"{message} {default_message}" if message is not None else default_message
                raise ValueError(error_msg)
            return func(args)
        return wrapper
    return decorator

def validate_phone_format(position, message=None):
    """Decorator to validate phone number format at a specific position"""
    def decorator(func):
        @wraps(func)
        def wrapper(args):
            if len(args) > position:
                phone = args[position]
                if not re.match(r"^\d{10}$", phone):
                    default_message = "Invalid phone number format. Use 10 digits."
                    error_msg = f"{message} {default_message}" if message is not None else default_message
                    raise ValueError(error_msg)
            return func(args)
        return wrapper
    return decorator