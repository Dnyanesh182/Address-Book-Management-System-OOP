class Person:
    def __init__(
        self,
        first_name: str,
        last_name: str,
        address: str,
        city: str,
        state: str,
        zip_code: str,
        phone_number: str,
        email: str,
    ) -> None:
        self.__first_name = first_name
        self.__last_name = last_name
        self.__address = address
        self.__city = city
        self.__state = state
        self.__zip_code = zip_code
        self.__phone_number = phone_number
        self.__email = email

    def get_full_name(self) -> str:
        return f"{self.__first_name} {self.__last_name}"

    def get_city(self) -> str:
        return self.__city

    def get_state(self) -> str:
        return self.__state

    def get_zip(self) -> str:
        return self.__zip_code

    def display(self) -> str:
        return (
            f"{self.__first_name} {self.__last_name}, "
            f"{self.__address}, {self.__city}, {self.__state} - {self.__zip_code}, "
            f"Phone: {self.__phone_number}, Email: {self.__email}"
        )


class AddressBook:
    def __init__(self) -> None:
        self.__persons = []

    def add_person(self, person: Person) -> None:
        if any(p.get_full_name().lower() == person.get_full_name().lower() for p in self.__persons):
            print("Duplicate entry found. Person not added.")
            return
        self.__persons.append(person)

    def search(self, key: str, value: str) -> list:
        value = value.lower()
        if key == "name":
            return [p for p in self.__persons if value in p.get_full_name().lower()]
        if key == "city":
            return [p for p in self.__persons if p.get_city().lower() == value]
        if key == "state":
            return [p for p in self.__persons if p.get_state().lower() == value]
        return []

    def sort(self, key: str) -> list:
        if key == "name":
            return sorted(self.__persons, key=lambda p: p.get_full_name().lower())
        if key == "city":
            return sorted(self.__persons, key=lambda p: p.get_city().lower())
        if key == "state":
            return sorted(self.__persons, key=lambda p: p.get_state().lower())
        if key == "zip":
            return sorted(self.__persons, key=lambda p: p.get_zip())
        return self.__persons

    def display(self, persons=None) -> None:
        persons = persons if persons is not None else self.__persons
        if not persons:
            print("No records found.")
            return
        for person in persons:
            print(person.display())


def main() -> None:
    address_book = AddressBook()

    address_book.add_person(Person("John", "Doe", "123 Main", "Pune", "MH", "411001", "9876543210", "john@mail.com"))
    address_book.add_person(Person("Jane", "Smith", "456 Park", "Mumbai", "MH", "400001", "9123456780", "jane@mail.com"))
    address_book.add_person(Person("Amit", "Sharma", "789 Lane", "Pune", "MH", "411002", "9988776655", "amit@mail.com"))

    print("All Records:")
    address_book.display()

    print("\nSearch by city (Pune):")
    address_book.display(address_book.search("city", "Pune"))

    print("\nSorted by name:")
    address_book.display(address_book.sort("name"))


if __name__ == "__main__":
    main()