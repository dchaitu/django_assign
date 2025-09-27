'''


In rating, we store the number of 1,2,3,4 & 5 ratings a movie has got in the following fields rating_one_count, rating_two_count,rating_three_count,rating_four_coun & rating_five_count respectively.
Ratings start with 0 by default.

'''
from django.db import models

from imdb.models.movie_model import Movie


class Rating(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    rating_one_count = models.IntegerField(default=0)
    rating_two_count = models.IntegerField(default=0)
    rating_three_count = models.IntegerField(default=0)
    rating_four_count = models.IntegerField(default=0)
    rating_five_count = models.IntegerField(default=0)

    def __str__(self):
        return  f'Rating for {self.movie_id}'
