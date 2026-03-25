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

    def get_full_name(self) -> str:
        return f"{self.first_name.lower()}_{self.last_name.lower()}"

    def display(self) -> str:
        return (
            f"{self.first_name} {self.last_name}, "
            f"{self.address}, {self.city}, {self.state} - {self.zip_code}, "
            f"Phone: {self.phone_number}, Email: {self.email}"
        )


class AddressBook:
    def __init__(self) -> None:
        self.persons = []

    def is_duplicate(self, person: Person) -> bool:
        for existing in self.persons:
            if existing.get_full_name() == person.get_full_name():
                return True
        return False

    def add_person(self, person: Person) -> None:
        if self.is_duplicate(person):
            print("Duplicate entry found. Person not added.")
            return
        self.persons.append(person)
        print("Person added successfully.")

    def create_person(self) -> Person:
        return Person(
            input("First Name: "),
            input("Last Name: "),
            input("Address: "),
            input("City: "),
            input("State: "),
            input("Zip Code: "),
            input("Phone Number: "),
            input("Email: "),
        )

    def add_multiple_persons(self) -> None:
        while True:
            person = self.create_person()
            self.add_person(person)

            choice = input("Add another person? (y/n): ").lower()
            if choice != "y":
                break

    def display_all(self) -> None:
        if not self.persons:
            print("Address book is empty.")
            return
        for person in self.persons:
            print(person.display())


def main() -> None:
    address_book = AddressBook()

    address_book.add_multiple_persons()
    address_book.display_all()


if __name__ == "__main__":
    main()