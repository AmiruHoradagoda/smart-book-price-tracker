from services.inventory import (
    add_book,
    delete_book,
    search_books,
    update_book,
    view_all_books,
)


def main():
    while True:
        print("=" * 40)
        print("       SMART BOOK PRICE TRACKER")
        print("=" * 40)
        print("\n 1. Scrape Books")
        print(" 2. Add Book")
        print(" 3. View All Books")
        print(" 4. Search Books")
        print(" 5. Update Book")
        print(" 6. Delete Book")
        print(" 0. Exit")
        print("\n" + "=" * 40)

        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                print("Scrape Books selected.")
            case "2":
                add_book()
            case "3":
                view_all_books()
            case "4":
                search_books()
            case "5":
                update_book()
            case "6":
                delete_book()
            case "0":
                print("Exiting...")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
