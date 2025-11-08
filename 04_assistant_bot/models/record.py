from typing import List
from .field import Name, Phone

class Record: 
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
    
    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def add_phones(self, phones: List[Phone]):
        for phone in phones:
            if not any(p.value == phone.value for p in self.phones):
                self.add_phone(phone.value)
    
    def edit_phone(self, old, new):
        old_record = self.get_phone(old)
        if old_record is None:
            raise KeyError(f"Can't find phone number {old} for {self.name.value}")

        old_record.value = new

    def get_phone(self, phone):
        return next((p for p in self.phones if p.value == phone), None)
    
    def remove_phone(self, phone):
        phone_to_remove = self.get_phone(phone)
        if phone_to_remove is None:
            raise KeyError(f"Can't find phone number {phone} for {self.name.value}")
        self.phones.remove(phone_to_remove)