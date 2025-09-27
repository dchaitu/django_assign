from django.db.models import Q

from imdb.interactors.storages.storage_interface import StorageInterface
from imdb.models.actor_model import Actor
from imdb.models.cast_model import Cast
from imdb.models.movie_model import Movie
from imdb.models.rating_model import Rating


class StorageImplementation(StorageInterface):
    def get_movies_released_in_summer_in_given_years(self):
        """
        :return: movie dict as in task 1
        May,June,July
        """

        movies = Movie.objects.filter(release_date__year__gte=2005, release_date__month__gte=5,
                                      release_date__year__lte=2010, release_date__month__lte=7, ).distinct()
        movie_names = [movie.name for movie in movies]
        return self.get_movies_by_given_movie_names(movie_names)

    def get_movie_names_with_actor_name_ending_with_smith(self):
        """
        :return:
        ["The Pursuit of Happyness", "Aladdin"]
        """
        selected_movies = Movie.objects.filter(actors__name__iendswith="Smith").distinct()
        movie_names = [movie.name for movie in selected_movies]
        return movie_names

    def get_movie_names_with_ratings_in_given_range(self):
        """
        :return:
        ["Avengers, End Game", "The Iron Man, Part 3"]
        """
        min_rating = Q(rating_five_count__gte=1000)
        max_rating = Q(rating_five_count__lte=3000)
        movie_names = Rating.objects.filter(min_rating & max_rating).values_list('movie__name', flat=True)

        return list(movie_names)

    def get_movie_names_with_ratings_above_given_minimum(self):
        """
        :return:
        ["Avengers, End Game", "The Iron Man, Part 3"]
        """
        released_year = Q(movie__release_date__year__gt=2000)
        min_five_rating = Q(rating_five_count__gte=500)
        min_four_rating = Q(rating_four_count__gte=1000)
        min_three_rating = Q(rating_three_count__gte=2000)
        min_two_rating = Q(rating_two_count__gte=4000)
        min_one_rating = Q(rating_two_count__gte=8000)
        movie_names = Rating.objects.filter(released_year &
                                            (
                                                    min_five_rating | min_four_rating | min_three_rating | min_two_rating | min_one_rating)).values_list(
            'movie__name', flat=True)

        return movie_names

    def get_movie_directors_in_given_year(self):
        year = 2000
        movies = Movie.objects.filter(release_date__year=year).select_related('director')
        director_names = []
        for movie in movies:
            if movie.director.name not in director_names:
                director_names.append(movie.director.name)
        return director_names

    def get_actor_names_debuted_in_21st_century(self):
        """
        :return:
        ["VD"]
        """
        year = 2000
        debut = Q(cast__is_debut_movie=True)
        twenty_first_century = Q(movie__release_date__year__gt=year)
        actors = Actor.objects.filter(debut & twenty_first_century)
        actor_names = [actor.name for actor in actors]
        return actor_names

    def get_director_names_containing_big_as_well_as_movie_in_may(self):
        """
        :return:
        ["James Cameron"]
        """
        month = 5
        word = "big"
        movie_release = Q(release_date__month=month)
        movie_word = Q(name__contains=word)
        movies = Movie.objects.filter(movie_release | movie_word).select_related('director').distinct()
        director_names = []
        for movie in movies:
            if movie.director.name not in director_names:
                director_names.append(movie.director.name)
        return director_names

    def get_director_names_containing_big_and_movie_in_may(self):
        """
        :return:
        ["James Cameron"]
        """
        month = 5
        word = "big"
        movie_release = Q(release_date__month=month)
        movie_word = Q(name__contains=word)
        movies = Movie.objects.filter(movie_release & movie_word).select_related('director').distinct()
        director_names = []
        for movie in movies:
            if movie.director.name not in director_names:
                director_names.append(movie.director.name)
        return director_names

    def reset_ratings_for_movies_in_this_year(self):
        """
        """

        year = 2000
        Rating.objects.filter(movie__release_date__year=year).update(
            rating_five_count=0, rating_four_count=0, rating_three_count=0,
            rating_two_count=0, rating_one_count=0)

    def get_movies_by_given_movie_names(movie_names):
        all_movies = []
        movie_cast_objs = Cast.objects.filter(movie__name__in=movie_names).select_related('movie__director', 'actor')
        movie_rating_objs = Rating.objects.filter(movie__name__in=movie_names).select_related('movie')

        rating_for_movies = {}
        all_casts = []
        for cast in movie_cast_objs:
            cast_obj = {}
            actor_obj = {}
            actor_obj.update({"name": cast.actor.name, "actor_id": cast.actor.actor_id, })
            cast_obj.update({"actor": actor_obj, "role": cast.role, "is_debut_movie": cast.is_debut_movie})
            all_casts.append(cast_obj)

        for cast in movie_cast_objs:
            movie_obj = {}
            movie_obj.update({"movie_id": cast.movie.movie_id, "name": cast.movie.name, "cast": all_casts,
                              "box_office_collection_in_crores": cast.movie.box_office_collection_in_crores,
                              "release_date": f'{cast.movie.release_date.year}-{cast.movie.release_date.month}-{cast.movie.release_date.day}',
                              "director_name": cast.movie.director.name})
            rating_obj = {}
            for rating in movie_rating_objs:
                rating_obj.update({"rating_for_movie_id": rating.movie.movie_id})
                total_rating = 1 * rating.rating_one_count + 2 * rating.rating_two_count + 3 * rating.rating_three_count + 4 * rating.rating_four_count + 5 * rating.rating_five_count
                count_of_rating = rating.rating_one_count + rating.rating_two_count + rating.rating_three_count + rating.rating_four_count + rating.rating_five_count
                average_rating = total_rating / count_of_rating
                rating_obj.update(
                    {"average_ratings": round(average_rating, 2), "total_number_of_ratings": count_of_rating})

            movie_obj.update(rating_obj)
            all_movies.append(movie_obj)

        return all_movies

    # Task 3
    def get_no_of_distinct_movies_actor_acted(actor_id):
        """
        :param actor_id: 'actor_1'
        :return:
        Number of movies he/she acted
    	Sample Output: 4
        """
        return Movie.objects.filter(actors__actor_id=actor_id).count()

    def get_movies_directed_by_director(director_obj):
        """
        :param director_obj: <Director: Director 1>
        :return:
        List of movie objects
        Sample Output: [<Movie: movie_1_obj>, <Movie: movie_2_obj>]
        """
        return Movie.objects.filter(director=director_obj)

    # Task 5 get
    def get_average_rating_of_movie(movie_obj):
        """
        :param movie_obj: <Movie: movie_1>
        :return:
        Average Rating
        Sample Output: 4.5
        """
        # AR = 1*a+2*b+3*c+4*d+5*e/(R)
        rating = Rating.objects.get(movie_id=movie_obj.movie_id)
        total_rating = 1 * rating.rating_one_count + 2 * rating.rating_two_count + 3 * rating.rating_three_count + 4 * rating.rating_four_count + 5 * rating.rating_five_count
        count_of_rating = rating.rating_one_count + rating.rating_two_count + rating.rating_three_count + rating.rating_four_count + rating.rating_five_count
        average_rating = total_rating / count_of_rating
        return average_rating

    def delete_movie_rating(movie_obj):
        """
        :param movie_obj: <Movie: movie_1>
        :return:
        """
        return Rating.objects.get(movie_id=movie_obj.movie_id).delete()

    def get_all_actor_objects_acted_in_given_movies(movie_objs):
        """
        :param movie_objs: [<Movie: movie_1>, <Movie: movie_2>, ..]
        :return:
        List of actor objects
        Sample Output: [<Actor: actor_1>, <Actor: actor_2>, ..]
        """

        # actors_list = []
        # for movie in movie_objs:
        #     for actor in movie.actors.all():
        #         if actor not in actors_list:
        #             actors_list.append(actor)
        actors_list = list(Actor.objects.filter(movie__in=movie_objs))
        return actors_list

    # Movie 8

    def update_director_for_given_movie(movie_obj, director_obj):
        """
        :param movie_obj: <Movie movie_1>
        :param director_obj: <Director: Director 1>
        :return:
        """
        movie = Movie.objects.get(movie_id=movie_obj.movie_id)
        movie.director = director_obj
        movie.save()

    # Movie 9
    def get_distinct_movies_acted_by_actor_whose_name_contains_john(self):
        """
        :return:
        movie_objs: [<Movie movie_1>, <Movie movie_2>, ..]
        """
        movie = Movie.objects.filter(actors__name__icontains="john").distinct()
        return movie

    # Task 10

    def remove_all_actors_from_given_movie(movie_obj):
        """
        :param movie_obj: <Movie: movie_1>
        :return:
        """
        movie_actors = movie_obj.actors.all()
        for a in movie_actors:
            movie_obj.actors.remove(a)

    # Task 11

    def get_all_rating_objects_for_given_movies(movie_objs):
        """
        :param movie_objs: [<Movie: movie_1>, <Movie: movie_2>, <Movie: movie_3>,..]
        :return:
        rating_objs: [<Rating: rating_1>, <Rating: rating_2>, ..]
        """
        try:

            rating = Rating.objects.filter(movie__in=movie_objs)
            return rating
        except Rating.DoesNotExist:
            print("Rating doesn't exist")
