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
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.phone_number = phone_number
        self.email = email

    def display(self) -> str:
        return (
            f"{self.first_name} {self.last_name}, "
            f"{self.address}, {self.city}, {self.state} - {self.zip_code}, "
            f"Phone: {self.phone_number}, Email: {self.email}"
        )


class AddressBook:
    def __init__(self) -> None:
        self.persons = []

    def add_person(self, person: Person) -> None:
        self.persons.append(person)

    def display_all(self) -> None:
        if not self.persons:
            print("Address book is empty.")
            return
        for person in self.persons:
            print(person.display())


def main() -> None:
    address_book = AddressBook()

    person1 = Person(
        "John", "Doe", "123 Main Street", "Pune", "Maharashtra",
        "411001", "9876543210", "john.doe@example.com"
    )

    person2 = Person(
        "Jane", "Smith", "456 Park Street", "Mumbai", "Maharashtra",
        "400001", "9123456780", "jane.smith@example.com"
    )

    address_book.add_person(person1)
    address_book.add_person(person2)

    address_book.display_all()


if __name__ == "__main__":
    main()