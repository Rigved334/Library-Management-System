import streamlit as st

# ---------- CLASSES ----------

class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies

    def borrow_book(self):
        if self.copies <= 0:
            raise ValueError("No copies available")
        self.copies -= 1

    def return_book(self):
        self.copies += 1


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow(self, book):
        if len(self.borrowed_books) >= 3:
            raise ValueError("Cannot borrow more than 3 books")
        book.borrow_book()
        self.borrowed_books.append(book.title)

    def return_book(self, book):
        if book.title not in self.borrowed_books:
            raise ValueError("This book was not borrowed by the member")
        book.return_book()
        self.borrowed_books.remove(book.title)


# ---------- SESSION STATE ----------

if "books" not in st.session_state:
    st.session_state.books = []

if "members" not in st.session_state:
    st.session_state.members = []


# ---------- HELPER FUNCTIONS ----------

def find_book(title):
    for book in st.session_state.books:
        if book.title.lower() == title.lower():
            return book
    return None


def find_member(name):
    for member in st.session_state.members:
        if member.name.lower() == name.lower():
            return member
    return None


# ---------- UI ----------

st.title("📚 Library Management System")

menu = st.sidebar.selectbox(
    "Select Action",
    [
        "Add Book",
        "Register Member",
        "Borrow Book",
        "Return Book",
        "View Books",
        "Borrowed Books Report",
    ],
)

# ---------- ADD BOOK ----------
if menu == "Add Book":
    st.header("Add a Book")

    title = st.text_input("Book Title")
    author = st.text_input("Author")
    copies = st.number_input("Copies", min_value=1, step=1)

    if st.button("Add Book"):
        st.session_state.books.append(Book(title, author, copies))
        st.success("Book added successfully")

# ---------- REGISTER MEMBER ----------
elif menu == "Register Member":
    st.header("Register Member")

    name = st.text_input("Member Name")

    if st.button("Register"):
        st.session_state.members.append(Member(name))
        st.success("Member registered")

# ---------- BORROW BOOK ----------
elif menu == "Borrow Book":
    st.header("Borrow Book")

    member_name = st.text_input("Member Name")
    book_title = st.text_input("Book Title")

    if st.button("Borrow"):
        try:
            member = find_member(member_name)
            book = find_book(book_title)

            if not member or not book:
                raise ValueError("Invalid member or book")

            member.borrow(book)
            st.success("Book borrowed successfully")

        except ValueError as e:
            st.error(str(e))

# ---------- RETURN BOOK ----------
elif menu == "Return Book":
    st.header("Return Book")

    member_name = st.text_input("Member Name")
    book_title = st.text_input("Book Title")

    if st.button("Return"):
        try:
            member = find_member(member_name)
            book = find_book(book_title)

            if not member or not book:
                raise ValueError("Invalid member or book")

            member.return_book(book)
            st.success("Book returned successfully")

        except ValueError as e:
            st.error(str(e))

# ---------- VIEW BOOKS ----------
elif menu == "View Books":
    st.header("Available Books")

    for book in st.session_state.books:
        st.write(
            f"📖 **{book.title}** | {book.author} | Copies: {book.copies}"
        )

# ---------- REPORT ----------
elif menu == "Borrowed Books Report":
    st.header("Borrowed Books Report")

    for member in st.session_state.members:
        st.write(f"👤 **{member.name}** → {member.borrowed_books}")