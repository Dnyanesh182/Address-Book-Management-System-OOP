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

    def create_and_add_person(self) -> None:
        first_name = input("Enter First Name: ")
        last_name = input("Enter Last Name: ")
        address = input("Enter Address: ")
        city = input("Enter City: ")
        state = input("Enter State: ")
        zip_code = input("Enter Zip Code: ")
        phone_number = input("Enter Phone Number: ")
        email = input("Enter Email: ")

        person = Person(
            first_name, last_name, address, city,
            state, zip_code, phone_number, email
        )
        self.add_person(person)

    def display_all(self) -> None:
        if not self.persons:
            print("Address book is empty.")
            return
        for person in self.persons:
            print(person.display())


def main() -> None:
    address_book = AddressBook()

    address_book.create_and_add_person()
    address_book.create_and_add_person()

    address_book.display_all()


if __name__ == "__main__":
    main()