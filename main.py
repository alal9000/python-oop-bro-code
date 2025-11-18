def print_address(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print_address(
    apartment=3, street="15 bigge st", city="Liverpool", state="NSW", zip=2070
)
