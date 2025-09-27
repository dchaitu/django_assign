'''

An Actor has

actor_id, a string of maximum 100 characters long, which can be used to uniquely identify an actor in the database.
a name, a string of maximum 100 characters long

'''
from django.db import models


class Actor(models.Model):
    actor_id = models.CharField(max_length=100, primary_key=True)
    name = models.CharField(max_length=100)
    GENDER = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    gender = models.CharField(max_length=1,choices=GENDER,default="M")


    def __str__(self):
        return self.name

    def get_actor_dict(self):
        return {"actor_id":self.actor_id,"name":self.name,"gender":self.gender}


'''
An actor can act in more than one movie.
A movie can have more than one actor.
An actor can have more than one role (a string of maximum 50 characters long) in the movie.
is_debut_movie a boolean in Cast represents if it is a debut movie for that specific actor and is false by default.

'''