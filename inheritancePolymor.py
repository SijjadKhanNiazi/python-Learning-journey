class MediaItem:
    def __init__(self, title,genre):
        self.title = title
        self.genre = genre
    def displayInfo(self):
        print(f"{self.title} has {self.genre}")
class book(MediaItem):
    def __init__(self, title, genre, author, pages):
        super().__init__(title, genre)
        self.author = author
        self.pages = pages
        print(f"book created : {self.title} by {self.author} ")
    def read(self):
        print(f"Reading '{self.title}' by {self.author}. It has {self.pages} pages.")
    def display_info(self):
        print(f"Book Title: {self.title} | Author: {self.author} | Genre: {self.genre} | Pages: {self.pages}")
class movie(MediaItem):
    def __init__(self, title, genre,director,duration_minutes):
        super().__init__(title, genre)
        self.director = director
        self.duration_minutes = duration_minutes
        print(f"Movie created: {self.title} directed by {self.director}")
    def watch(self):
        print(f"Watching '{self.title}' directed by {self.director}. Duration: {self.duration_minutes} minutes.")
    def display_info(self):
        print(f"Movie Title: {self.title} | Director: {self.director} | Genre: {self.genre} | Duration: {self.duration_minutes} min")

mediaItem = MediaItem("unkown media","miscellaneous")
my_book = book("the hitchiker's guides to galaxy","sci-fi","douglas adams",193)
my_movie = movie("Inception", "Sci-Fi", "Christopher Nolan", 148)
mediaItem.displayInfo()
my_book.read()
my_book.displayInfo()
my_movie.watch()
my_movie.display_info()

mediacolection = [mediaItem, my_book, my_movie]
print("-------polymorphism------\n\n")
for item in mediacolection:
    item.displayInfo()