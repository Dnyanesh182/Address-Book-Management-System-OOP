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
        return f"{self.first_name} {self.last_name}"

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

    def sort_by_name(self) -> None:
        sorted_list = sorted(self.persons, key=lambda p: p.get_full_name().lower())
        self._display(sorted_list)

    def sort_by_city(self) -> None:
        sorted_list = sorted(self.persons, key=lambda p: p.city.lower())
        self._display(sorted_list)

    def sort_by_state(self) -> None:
        sorted_list = sorted(self.persons, key=lambda p: p.state.lower())
        self._display(sorted_list)

    def sort_by_zip(self) -> None:
        sorted_list = sorted(self.persons, key=lambda p: p.zip_code)
        self._display(sorted_list)

    def _display(self, persons) -> None:
        if not persons:
            print("No records found.")
            return
        for person in persons:
            print(person.display())


def main() -> None:
    address_book = AddressBook()

    # Sample data
    address_book.add_person(Person("John", "Doe", "123 Main", "Pune", "MH", "411001", "9876543210", "john@mail.com"))
    address_book.add_person(Person("Jane", "Smith", "456 Park", "Mumbai", "MH", "400001", "9123456780", "jane@mail.com"))
    address_book.add_person(Person("Amit", "Sharma", "789 Lane", "Pune", "MH", "411002", "9988776655", "amit@mail.com"))

    print("Sort by Name:")
    address_book.sort_by_name()

    print("\nSort by City:")
    address_book.sort_by_city()

    print("\nSort by State:")
    address_book.sort_by_state()

    print("\nSort by Zip Code:")
    address_book.sort_by_zip()


if __name__ == "__main__":
    main()