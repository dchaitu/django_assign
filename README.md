# django_assign

Django ORM assignments built around a small IMDb-style movie database.

## What it covers

The `imdb` app models:

- **Movie**: name, id, release date, box-office collection (in crores) and one director
- **Actor**, with gender
- **Director**
- **Cast**: the many-to-many link between movies and actors, with the role and whether it was the actor's debut
- **Rating**: counts of one- to five-star ratings per movie

The scripts in `imdb/utils/` (`task_*.py`, `assignment_*.py`) are ORM exercises, for example:

- movies released in summer in given years
- movies with ratings in a given range or above a minimum
- actors who debuted in the 21st century
- female cast details for movies with more than five female cast members
- removing all actors from a movie, or resetting ratings for movies in a year

## Tech stack

Python, Django, SQLite, pytest (pytest-django)

## How to run

```bash
pip install django pytest pytest-django
python manage.py makemigrations imdb
python manage.py migrate
python manage.py shell      # import and call the functions in imdb/utils/
pytest
```

## Status

Learning exercises for Django models and querysets.
