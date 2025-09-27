import abc
from typing import List


class StorageInterface(abc.ABC):

    @abc.abstractmethod
    def get_movies_released_in_summer_in_given_years(self):
        pass
    @abc.abstractmethod
    def get_movie_names_with_actor_name_ending_with_smith(self):
        pass
    @abc.abstractmethod
    def get_movie_names_with_ratings_in_given_range(self):
        pass

    @abc.abstractmethod
    def get_movie_names_with_ratings_above_given_minimum(self):
        pass

    @abc.abstractmethod
    def get_movie_directors_in_given_year(self):
        pass

    @abc.abstractmethod
    def get_actor_names_debuted_in_21st_century(self):
        pass

    @abc.abstractmethod
    def get_director_names_containing_big_as_well_as_movie_in_may(self):
        pass

    @abc.abstractmethod
    def get_director_names_containing_big_and_movie_in_may(self):
        pass

    @abc.abstractmethod
    def reset_ratings_for_movies_in_this_year(self):
        pass

    @abc.abstractmethod
    def get_movies_by_given_movie_names(movie_names: List):
        pass

    @abc.abstractmethod
    def get_no_of_distinct_movies_actor_acted(actor_id: str):
        pass


    @abc.abstractmethod
    def get_movies_directed_by_director(director_obj):
        pass

    # Task 5 get
    @abc.abstractmethod
    def get_average_rating_of_movie(movie_obj):
        pass
    @abc.abstractmethod
    def delete_movie_rating(movie_obj):
        pass
    @abc.abstractmethod
    def get_all_actor_objects_acted_in_given_movies(movie_objs):
        pass

    # Movie 8
    @abc.abstractmethod
    def update_director_for_given_movie(movie_obj, director_obj):
        pass

    @abc.abstractmethod  # Movie 9
    def get_distinct_movies_acted_by_actor_whose_name_contains_john(self):
        pass

    # Task 10
    @abc.abstractmethod
    def remove_all_actors_from_given_movie(movie_obj):
        pass

    # Task 11
    @abc.abstractmethod
    def get_all_rating_objects_for_given_movies(movie_objs):
        pass
