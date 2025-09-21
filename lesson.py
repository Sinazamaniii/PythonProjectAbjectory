class Lesson:
    def __init__(self, book, chapter, page):
        self.book = book
        self.chapter = chapter
        self.page = page


    def save(self):
        print("save", self.book, self.chapter, self.page)