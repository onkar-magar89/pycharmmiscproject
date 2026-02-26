from app.db import DatabaseManager

import logging
logging.basicConfig(
    level = logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(filename)s: %(lineno)d | %(message)s",
    filename="app.log",
    filemode="a"
)
class CliApp:
    def __init__(self):
        self.logged_in = False
        self.db = DatabaseManager()
    def run(self) -> None:
        """ Main entry point of the CLI application. """

        self.db.initialize_database()

        while True:

            if not self.logged_in:

                print("\n ==== Cli Crud App ====")
                print("1. Create User")
                print("2. View Users")
                print("3. Update User")
                print("4. Delete User")
                print("5. Search User")
                print("6. Login")
                print("7. Exit")

                choice = input("Choose Option: ")

                if choice == '1':
                    self.create_user_flow()

                elif choice == '2':
                    self.view_users_flow()

                elif choice == '3':
                    self.update_user_flow()

                elif choice == '4':
                    self.delete_user_flow()

                elif choice == '5':
                    self.search_user_flow()

                elif choice == '6':
                    self.login_flow()

                elif choice == '7':
                    break

                else:
                    print("invalid Choice")
            else:

                print("\n User Menu ")
                print("1. View Users ")
                print("2. Logout ")

                choice = input("Choose Option: ")

                if choice == '1':
                    self.view_users_flow()

                elif choice == '2':
                    print("Logged out ")
                    self.logged_in = False

                else:
                    print("Invalid Choice")



    def create_user_flow(self) -> None:
        """Handle User Creation."""

        name = input("Enter name : ")
        email = input("Enter email : ")
        password = input("Enter password")

        try:
            self.db.create_user(name,email,password)
            print("User created successfully ")

        except ValueError as e:
            print(e)

    def view_users_flow(self) -> None:
        """Display all Users."""

        print("\nSort Users By:")
        print("1. Name")
        print("2. Email")

        sort_choice = input("Choose sorting field: ")

        print("\nOrder:")
        print("1. Ascending")
        print("2. Descending")

        order_choice = input("Choose order: ")

        sort_by = "name" if sort_choice == '1' else "email"
        order = "ASC" if order_choice == '1' else "DESC"

        users = self.db.get_all_users(sort_by, order)

        print("\nAll Existing Users:")
        for user in users:
            print("\n----------------------")
            print(f"ID: {user[0]}")
            print(f"Name: {user[1]}")
            print(f"Email: {user[2]}")
            print(f"Created At: {user[5]}")
            print(f"Updated At: {user[6]}")

    def search_user_flow(self) -> None:
        """Handle user search."""

        keyword = input("Enter name to search: ")

        results = self.db.search_users(keyword)

        if not results:
            print("\nNo users found")
            return

        print("\nMatching Users")
        for user in results:
            print(user)


    def update_user_flow(self) -> None:
        """Handle Updating a user."""

        user_id = (int(input("Enter the User ID for Update: ")))
        new_name = input("Enter New Name: ")
        new_email = input("Enter New Email: ")

        self.db.update_user(user_id,new_name,new_email)

        print("\nUser Updated Successfully")


    def delete_user_flow(self) -> None:
        """Handle user deletion."""

        user_id = int(input("\nEnter the user ID to delete: "))
        self.db.delete_user(user_id)

        print("User deleted successfully ")


    def login_flow(self) -> None:
        """Handle user login."""

        email = input("Enter email for Login:")
        password = input("Enter Password Minimum 8 Character: ")

        if self.db.verify_user(email,password):
            print("Login successful")
            self.logged_in = True
        else:
            print("Invalid Credentials")


if __name__ == "__main__":
    app = CliApp()
    app.run()