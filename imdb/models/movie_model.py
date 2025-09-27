from django.db import models

from imdb.models.actor_model import Actor
from imdb.models.cast_model import Cast
from imdb.models.director_model import Director


class Movie(models.Model):
    name = models.CharField(max_length=100)
    movie_id = models.CharField(max_length=100, primary_key=True)
    actors = models.ManyToManyField(Actor,through=Cast)
    release_date = models.DateField()
    box_office_collection_in_crores = models.FloatField()
    director = models.ForeignKey(Director, on_delete=models.CASCADE)

    def __str__(self):
        return  self.name

    def get_movie_dict(self):
        return {"movie_id":self.movie_id,"name":self.name ,"release_date":self.release_date.strftime("%d-%m-%Y"),"director":self.director.name}



