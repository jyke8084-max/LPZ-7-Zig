class SpaceSection:
    def __init__(self, name, oxygen, temperature, access_code):
        self.name = name
        self.__oxygen_level = oxygen
        self.__temperature = temperature
        self.__access_code = access_code
        self.__captain_password = "admin123"  # Секретный пароль капитана

    # Геттеры
    def get_oxygen(self):
        return self.__oxygen_level

    def get_temperature(self):
        return self.__temperature

    def get_access_code(self, password):
        if password == self.__captain_password:
            return self.__access_code
        else:
            return None

    # Сеттеры
    def set_oxygen(self, level):
        if 0 <= level <= 100:
            self.__oxygen_level = level
            return True
        else:
            return False

    def set_temperature(self, temp):
        if -50 <= temp <= 50:
            self.__temperature = temp
            return True
        else:
            return False

    def set_access_code(self, old_code, new_code):
        if old_code == self.__access_code:
            if len(str(new_code)) == 4 and str(new_code).isdigit():
                self.__access_code = str(new_code)
                return True
            else:
                return False
        else:
            return False