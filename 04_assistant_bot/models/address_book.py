from collections import UserDict
from .record import Record

class AddressBook(UserDict):

    def add_record(self, record: Record):
        if record.name.value in self.data:
            existing = self.find(record.name.value)
            existing.add_phones(record.phones)
            return
        self.data[record.name.value] = record
    
    def modify(self, name, old_phone, new_phone):
        if name in self.data:
            existing = self.find(name)
            existing.edit_phone(old_phone, new_phone)
    
    def find(self, name):
        return self.data.get(name)
    
    def delete(self, name):
        self.data.pop(name, None)
