from rental_system import Client, RentalSystem

# Створюємо систему прокату
system = RentalSystem('cars.csv')

# Створюємо клієнта
client = Client("Андрій")

# Переглядаємо доступні авто
client.view_available_cars(system)

# Бронюємо авто з ID 2
client.book_car(2, system)

# Переглядаємо доступні авто ще раз
client.view_available_cars(system)
