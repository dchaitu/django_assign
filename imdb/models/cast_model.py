from django.db import models


class Cast(models.Model):
    movie = models.ForeignKey('Movie', on_delete=models.CASCADE)
    actor = models.ForeignKey('Actor', on_delete=models.CASCADE)
    role = models.CharField(max_length=50)
    is_debut_movie = models.BooleanField()

    def __str__(self):
        return  self.role

    def get_cast_dict(self):
        return {"actor":self.actor.get_actor_dict(),"role":self.role,"is_debut_movie":self.is_debut_movie}
