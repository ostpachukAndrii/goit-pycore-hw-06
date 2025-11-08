from colorama import Fore, Style
from contacts import parse_input, parse_modify_record, parse_add_record
from models.address_book import AddressBook

def main():
    contacts = {}
    print(Fore.GREEN + "Welcome to the assistant bot!")
    book = AddressBook()
    while True:
        user_input = input(Fore.BLUE + "Enter a command: ").strip().lower()
        command, args = parse_input(user_input)

        try:
            if command in ["close", "exit"]:
                print(Fore.GREEN + "Good bye!")
                break
            elif command == "hello":
                print(Fore.GREEN + "Hi! How can I help you?")
            elif command == "add":
                record = parse_add_record(args)
                book.add_record(record)
                record = book.get(record.name.value)
                print(Fore.GREEN + f"New contact was added: {record}")
            elif command == "modify":
                name, old_phone, new_phone = parse_modify_record(args)
                book.modify(name, old_phone, new_phone)
                record = book.get(name)
                print(Fore.GREEN + f"Contact was modified: {record}")
            elif command == "all":
                for name, record in book.data.items():
                    print(record)
            else:
                print(Fore.RED + "Invalid command.")
        except Exception as e:
                print(Fore.RED + f"Exception {e}")

if __name__ == "__main__":
    main()