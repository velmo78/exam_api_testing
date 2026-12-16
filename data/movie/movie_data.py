from utils.data_generator import DataGenerator
def get_movie_payload():
  return {
          "name": DataGenerator.movie_name_generator(),
          "imageUrl": DataGenerator.movie_image_url_generator(),
          "price": DataGenerator.movie_price_generator(),
          "description": DataGenerator.movie_description_generator(),
          "location": DataGenerator.movie_location_generator(),
          "published": True,
          "genreId": DataGenerator.genre_id_generator()
  }
