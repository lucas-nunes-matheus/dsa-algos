class Media:
    def __init__(self, title: str, year: int) -> None:
        self.title = title
        self.year = year
    
    def info(self) -> None:
        print(f"{self.title} ({self.year})")

class Album(Media):
    def __init__(self, title, year, cover: bool) -> None:
        super().__init__(title, year)
        self.cover = cover

    def info(self) -> None:
        print(f"{super().info()} - {self.cover=}")

class Song(Media):
    def __init__(self, title, year, duration: int) -> None:
        super().__init__(title, year)
        self.duration = duration

    def info(self) -> None:
        print(f"{super().info()} - {self.duration=}")