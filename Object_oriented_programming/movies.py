
class Movie:

    title:str
    director:str
    language:str
    genre:str
    runtime:int

    def __init__(self,title,director,language,genre,runtime):
        self.title = title
        self.director = director
        self.language = language
        self.genre = genre
        self.runtime = runtime

    def display_movie(self):
        print(self.title,self.director,self.language,self.genre,self.runtime)


movie1 = Movie("The Godfather","Francis Ford Coppola","English","Crime",175)
movie2 = Movie("Drishyam","Jeethu Joseph","Malayalam","Thriller",160)

movie1.display_movie()
movie2.display_movie()
