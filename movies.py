import statistics
import random
import matplotlib.pyplot as plt


def initial_menu(menu):
  print()
  print("Menu")
  for position, description in menu.items():
    print(f"{position}: {description}")


def show_movie_list(movies):
    print(f"{len(movies)} movies in total")
    for movie, rating in movies.items():
      print(f"{movie}: {rating}")


def add_movie(movies):
  name_of_movie = input("Enter new movie name: ")
  rating_of_movie = float(input("Enter new movie rating (0-10): "))
  movies[name_of_movie] = rating_of_movie
  print("Movie movie successfully added")


def del_movie(movies):
  movie_name = input("Enter a movie name: ")
  if movie_name in movies:
    del movies[movie_name]
    print("The movie was successfully deleted!")
  else:
    print(f"The movie does not exist!")


def update_movie(movies):
  movie_name = input("Enter a movie name: ")
  if movie_name in movies:
    movie_rating = int(input("Enter the rating: "))
    movies[movie_name] = movie_rating
    print("The movie was updated")
  else:
    print("This is an Error, the movie does not exixt!")
      
    
def stats(movies):
  total_rating = 0
  for rating in movies.values():
    total_rating += rating 
  average_rating = total_rating / len(movies)
  movies_odered_list = sorted(list(movies.values()))
  movies_median = statistics.median(movies_odered_list)
  print(f"Average rating: {average_rating}")
  print(f"Median rating: {movies_median}")
  max_rating = max(movies, key=lambda k: movies[k])
  print("The best is(are): ", end = "")
  for movie,rating in movies.items():
    if rating == movies[max_rating]:
      print(f"{movie}: {rating};  ",end = "")
  print()
  min_rating = min(movies, key=lambda k: movies[k])
  print("The worst ist(are): ", end = "")
  for movie,rating in movies.items():
    if rating == movies[min_rating]:
      print(f"{movie}: {rating};  ", end = "")
 
     
def random_movie(movies):
  random_choice_movie = random.choice(list(movies.items()))
  print(f"{random_choice_movie[0]} : {random_choice_movie[1]}")


def search_movie(movies):
  part_of_movie_name = input("Enter part of movie name: ")
  for movie, rating in movies.items():
    if part_of_movie_name.lower() in movie.lower():
      print(f"{movie}: {rating}")


def sort_movie(movies):
  sorted_movies = dict(sorted(movies.items(), key = lambda x:  x[1], reverse = True))
  for movie, rating in sorted_movies.items():
    print(f"{movie}: {rating}")


def rating_histogram(movies):
  ratings_list = []
  for rating in movies.values():
    ratings_list.append(rating)
  plt.hist(ratings_list, bins=50, color="blue", edgecolor="black")
  plt.xlabel("Ratings")
  plt.title("Rating Histogram")
  histogram_file_name = input("Enter a name to save the file as png or jpg: ")
  plt.savefig("histogram_file_name")
  print(f"Histogram is now  as {histogram_file_name} saved")


def action_choice(get_input_choice, menu, movies):
  if get_input_choice == 1:
    show_movie_list(movies)
  elif get_input_choice == 2:
    add_movie(movies)
  elif get_input_choice == 3:
    del_movie(movies)
  elif get_input_choice == 4:
    update_movie(movies)
  elif get_input_choice == 5:
    stats(movies)
  elif get_input_choice == 6:
    random_movie(movies)
  elif get_input_choice == 7:
    search_movie(movies)
  elif get_input_choice == 8:
    sort_movie(movies)
  elif get_input_choice == 9:
    rating_histogram(movies)


def main():
  # Dictionary to store the movies and the rating
  movies = {
      "The Shawshank Redemption": 9.5,
      "Pulp Fiction": 8.8,
      "The Room": 3.6,
      "The Godfather": 9.2,
      "The Godfather: Part II": 9.0,
      "The Dark Knight": 9.0,
      "12 Angry Men": 8.9,
      "Everything Everywhere All At Once": 8.9,
      "Forrest Gump": 8.8,
      "Star Wars: Episode V": 8.7
  }


  menu = {
      1: "List movies",
      2: "Add movie", 
      3: "Delete movie",
      4: "Update movie", 
      5: "Stats",
      6: "Random movie",
      7: "Search movie",
      8: "Movies sorted by rating",
      9: "Create Rating Histogram"
  }

  
  print("********** My Movies Database **********")
  while True:
    #TO DO Schleife break condition is missing
    initial_menu(menu)
    print()
    get_input_choice = int(input("Enter choice 1-9: "))
    print()
    action_choice(get_input_choice, menu, movies)
    print()
    enter_input = input("Please press Enter to continue: ")
    

if __name__ == "__main__":
  main()
