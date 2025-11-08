from models.record import Record
from validators import validate_args_count, validate_phone_format

def parse_input(user_input):
    parts = user_input.split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.strip().lower(), args

@validate_args_count(2, "Add command requires two args.")
@validate_phone_format(1, "Second argument is phone number of contact.")
def parse_add_record(args):
    name, phone = args
    record = Record(name)
    record.add_phone(phone)
    return record

@validate_args_count(3, "Modify command requires three args: name, old phone, new phone.")
@validate_phone_format(1, "Second argument (old phone) must be valid phone number.")
@validate_phone_format(2, "Third argument (new phone) must be valid phone number.")
def parse_modify_record(args):
    name, old, new = args
    return name, old, new