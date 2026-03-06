class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Nama Restoran : {self.restaurant_name}")
        print(f"Jenis Masakan : {self.cuisine_type}")

    def open_restaurant(self):
        print(f"Restoran {self.restaurant_name} sekarang buka!")


# Membuat instance dari kelas Restaurant
restaurant = Restaurant("Selera Nusantara", "Masakan Indonesia")

# Mencetak atribut secara terpisah
print(f"Selamat datang di {restaurant.restaurant_name}.")
print(f"Menyediakan jenis Masakan {restaurant.cuisine_type}.")

# Memanggil metode
restaurant.describe_restaurant()
restaurant.open_restaurant()