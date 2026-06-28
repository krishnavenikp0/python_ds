
class Movie:

    def __init__(self):
        self.filim = []

    def post(self,**kwargs):
        self.filim.append(kwargs)
        print("Movies has been updated")

    def get(self):
        print(self.filim)

    def retrieve(self,id=None):
        data = [m for m in self.filim if m["id"] == id]
        print(data)

    def put(self,id=None,**kwargs):
        movie = [m for m in self.filim if m["id"] == id][0]
        movie.update(kwargs)
        print("Movie has been updated.")

    def delete(self,id=None):
        movie = [m for m in self.filim if m["id"] == id][0]
        self.filim.remove(movie)
        print("Movie has been deleted.")


movie_instance = Movie()

movie_instance.post(id=1,title="kgf",genre="action",language="telugu",runtime=160)
movie_instance.post(id=2,title="kgf2",genre="action",language="telugu",runtime=160)
movie_instance.post(id=3,title="dhrisyam",genre="drama",language="malayalam",runtime=120)

#movie_instance.get()

#movie_instance.retrieve(id=3)

# movie_instance.put(id=3,genre="thriller",runtime=140)
# movie_instance.retrieve(id=3)

movie_instance.delete(id=2)
movie_instance.get()