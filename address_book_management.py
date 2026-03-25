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
        return f"{self.first_name.lower()} {self.last_name.lower()}"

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

    def search_by_name(self, name: str) -> None:
        results = [
            p for p in self.persons
            if name.lower() in p.get_full_name()
        ]
        self._display_results(results)

    def search_by_city(self, city: str) -> None:
        results = [
            p for p in self.persons
            if p.city.lower() == city.lower()
        ]
        self._display_results(results)

    def search_by_state(self, state: str) -> None:
        results = [
            p for p in self.persons
            if p.state.lower() == state.lower()
        ]
        self._display_results(results)

    def _display_results(self, results) -> None:
        if not results:
            print("No matching records found.")
            return
        for person in results:
            print(person.display())


def main() -> None:
    address_book = AddressBook()

    # Sample data
    address_book.add_person(Person("John", "Doe", "123 Main", "Pune", "MH", "411001", "9876543210", "john@mail.com"))
    address_book.add_person(Person("Jane", "Smith", "456 Park", "Mumbai", "MH", "400001", "9123456780", "jane@mail.com"))
    address_book.add_person(Person("Amit", "Sharma", "789 Lane", "Pune", "MH", "411002", "9988776655", "amit@mail.com"))

    print("Search by name (John):")
    address_book.search_by_name("John")

    print("\nSearch by city (Pune):")
    address_book.search_by_city("Pune")

    print("\nSearch by state (MH):")
    address_book.search_by_state("MH")


if __name__ == "__main__":
    main()