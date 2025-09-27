import abc
from typing import Dict


class MoviePresenterInterface(abc.ABC):
    def get_movies_by_given_movie_names(movie_names) -> Dict:
        pass

