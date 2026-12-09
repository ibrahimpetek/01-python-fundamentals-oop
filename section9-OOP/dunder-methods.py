class Book:
    def __init__(self, title: str, author: str, pages: int) -> None:
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self) -> str:
        # Son kullanıcıya / print() çıktısına yönelik okunabilir metin
        return f"'{self.title}' - {self.author} ({self.pages} sayfa)"

    def __repr__(self) -> str:
        # Geliştirici / liste içi / debug çıktısı için net gösterim
        return f"Book(title={self.title!r}, author={self.author!r}, pages={self.pages})"

    def __eq__(self, other: object) -> bool:
        # İki kitabın eşitliğini belirleme kuralı
        if not isinstance(other, Book):
            return NotImplemented
        return (self.title, self.author, self.pages) == (
            other.title,
            other.author,
            other.pages,
        )


b1 = Book("Clean Code", "Robert C. Martin", 464)
b2 = Book("Clean Code", "Robert C. Martin", 464)

print(b1)       # __str__ çalışır -> 'Clean Code' - Robert C. Martin (464 sayfa)
print([b1])     # Liste içinde __repr__ çalışır -> [Book(title='Clean Code', ...)]
print(b1 == b2) # __eq__ çalışır -> True (yazmasaydık bellek adresi farklı olduğu için False dönerdi)