from imdb.models.cast_model import Cast
from imdb.models.rating_model import Rating
import json

class MoviePresenterImplementation:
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

        all_movies_dict = {"all_movies":all_movies}
        all_movies_json = json.dumps(all_movies_dict)
        return all_movies_json