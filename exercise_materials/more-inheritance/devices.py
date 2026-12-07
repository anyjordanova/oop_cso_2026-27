from types import NotImplementedType


class SmartDevice:
    __device_id = int
    _is_on = bool
    __location = str
    __DEFAULT_DEVICE_ID = "DEV_DEFAULT"

    def __init__(self, device_id: str | None, location: str | None, is_on: bool = False):
        self.__device_id = SmartDevice.format_device_id(device_id)
        self._is_on = is_on
        self.__location = SmartDevice.format_location(location)

    def get_device_id(self) -> str:
        """
        Get the device id of the smart device
        Returns: Device id of the smart device
        """
        return self.__device_id

    def get_is_on(self) -> bool:
        return self._is_on

    def get_location(self) -> str:
        return self.__location

    def turn_on(self) -> None:
        """
        Turn on the smart device
        Returns: True if the device is turned on, False otherwise
        """
        self._is_on = True

    def turn_off(self) -> None:
        """
        Turn off the smart device
        Returns: True if the device is turned off, False otherwise
        """
        self._is_on = False

    def get_status_report(self) -> str:
        """
        Get the status report of the smart device
        Returns: Status report of the smart device
        """
        return f"Device class: {self.__class__.__name__}, Device ID: {self.__device_id}, Location: {self.__location}, Power Status: {SmartDevice.translate_power_status(self._is_on)}"

    def __str__(self) -> str:
        """
        String representation of the smart device
        Returns: String representation of the smart device
        """
        return f"This is a device with ID {self.__device_id} on location: {self.__location} and is currently  {SmartDevice.translate_power_status(self._is_on)}"

    def __eq__(self, other) -> bool | NotImplementedType:
        """
        Check if two smart devices are equal based on their device id
        Args:
            other (SmartDevice): Another smart device to compare with
        
        Returns: True if the two smart devices have the same device id, False otherwise
        """

        if not isinstance(other, SmartDevice):
            return NotImplemented

        if self.__device_id == other.get_device_id():
            return True
        return False

    def __repr__(self):
        """
        Developer-faced representation of the smart device
        Returns: Representation of the smart device
        """
        return f"{self.__class__.__name__}(device_id={self.__device_id}, location={self.__location}, is_on={self._is_on})"

    @staticmethod
    def translate_power_status(is_on: bool) -> str:
        """
        Translate the power status of the smart device into a human-readable string
        Args:
            is_on (bool): Power status of the smart device
        
        Returns: "ON" if the device is on, "OFF" if the device is off
        """
        return "ON" if is_on else "OFF"

    @staticmethod
    def format_device_id(device_id: str | None) -> str:
        """
        Format and validate device_id into correct form
        Args:
            device_id (str) : inputted device_id

        Returns: device_id in right format
        """
        # no dev id -> set to default
        if device_id is None or len(device_id) == 0:
            return SmartDevice.__DEFAULT_DEVICE_ID

        # split into parts by "_"
        device_id_validation = device_id.split("_")

        # if first part of device validation string is not DEV, add it
        if device_id_validation[0].upper() != "DEV":
            return "DEV_" + device_id

        # all ok, no need to change
        return device_id

    @staticmethod
    def format_location(location: str | None) -> str:
        """
        Validate and format location
        Args:
            location (str): Location of the smart device

        Returns: formatted location
        """
        if location is None:
            return "No Location"
        return location


class SmartLight(SmartDevice):
    __brightness = int
    __min_brightness = 1
    __max_brightness = 10

    def __init__(self, device_id: str | None, location: str | None, is_on: bool = False, brightness: int = 1):
        super().__init__(device_id, location, is_on)

        if SmartLight.validate_brightness(brightness):
            self.__brightness = brightness
        else:
            self.__brightness = SmartLight.__min_brightness

    def get_brightness(self) -> int:
        """
        Get the brightness of the smart light
        Returns: Brightness of the smart light

        """
        return self.__brightness

    def brighten(self) -> None:
        """
        Brighten the smart light by 1 unit
        Returns: None
        """
        if self.__brightness < SmartLight.__max_brightness:
            self.__brightness += 1
        else:
            print(f"Brightness is already at maximum value of {SmartLight.__max_brightness}.")

    def dim(self) -> None:
        """
        Dim the smart light by 1 unit
        Returns: None
        """
        if self.__brightness > SmartLight.__min_brightness:
            self.__brightness -= 1
        else:
            print(f"Brightness is already at minimum value of {SmartLight.__min_brightness}.")

    def get_status_report(self) -> str:
        """
        Get the status report of the smart light
        Returns: Status report of the smart light
        """
        base_report = super().get_status_report()
        return f"{base_report}, Brightness: {self.__brightness}"

    def __str__(self) -> str:
        """
        String representation of the smart light
        Returns: String representation of the smart light
        """
        base_str = super().__str__()
        return f"{base_str}, Brightness: {self.__brightness}"

    def __eq__(self, other):
        """
        Check if two smart lights are equal based on their device id and brightness
        Args:
            other (SmartLight): Another smart light to compare with
        Returns: True if the two smart lights have the same device id and brightness, False otherwise
        """

        if not isinstance(other, SmartLight):
            return NotImplemented

        # If base class comparison fails, return False
        if not super().__eq__(other):
            return False

        # Compare location
        if self.get_location() != other.get_location():
            return False

        # Compare power status
        if self.get_is_on() != other.get_is_on():
            return False

        # Compare brightness
        if self.__brightness == other.get_brightness():
            return True

        return False

    def __repr__(self):
        """
        Developer-faced representation of the smart light
        Returns: Representation of the smart light
        """
        base_repr = super().__repr__().strip(")")
        return f"{base_repr}, brightness: {self.__brightness})"

    @staticmethod
    def validate_brightness(brightness: int) -> bool:
        """
        Validate the brightness value for the smart light
        Args:
            brightness (int): Brightness value to validate

        Returns: True if the brightness value is within the acceptable range, False otherwise

        """
        if brightness < SmartLight.__min_brightness:
            print(f"Brightness value {brightness} is below acceptable limit. Minimum is {SmartLight.__min_brightness}.")
            return False

        if brightness > SmartLight.__max_brightness:
            print(
                f"Brightness value {brightness} is above acceptable limit. Maximmum is {SmartLight.__min_brightness}.")
            return False

        return True


class Thermostat(SmartDevice):
    __target_temperature = float
    __min_temperature = 16
    __max_temperature = 32

    def __init__(self, device_id: str | None, location: str | None, is_on: bool = False,
                 target_temperature: float = 30):
        super().__init__(device_id, location, is_on)

        if Thermostat.validate_temperature(target_temperature):
            self.__target_temperature = target_temperature
        else:
            self.__target_temperature = Thermostat.__min_temperature

    def get_target_temperature(self) -> float:
        """
        Get the target temperature of the thermostat
        Returns: Target temperature of the thermostat
        """
        return self.__target_temperature

    def set_target_temperature(self, target_temperature: float) -> None:
        """
        Set the target temperature of the thermostat
        Args:
            target_temperature (float): Target temperature value to set
        Returns: None
        """
        if Thermostat.validate_temperature(target_temperature):
            self.__target_temperature = target_temperature
        else:
            print(
                f"Target temperature value {target_temperature} is not valid. Keeping previous value of {self.__target_temperature}.")

    def get_status_report(self) -> str:
        """
        Get the status report of the thermostat
        Returns: Status report of the thermostat
        """
        base_report = super().get_status_report()
        return f"{base_report}, Target Temperature: {self.__target_temperature}"

    def __str__(self) -> str:
        """
        String representation of the thermostat
        Returns: String representation of the thermostat
        """
        base_str = super().__str__()
        return f"{base_str}, Target Temperature: {self.__target_temperature}"

    def __eq__(self, other) -> bool | NotImplementedType:
        """
        Check if two thermostats are equal based on their device id and target temperature
        Args:
            other (Thermostat): Another thermostat to compare with
        Returns: True if the two thermostats have the same device id and target temperature, False otherwise
        """
        if not isinstance(other, Thermostat):
            return NotImplemented

        # If base class comparison fails, return False
        if not super().__eq__(other):
            return False

        # Compare location
        if self.get_location() != other.get_location():
            return False

        # Compare power status
        if self.get_is_on() != other.get_is_on():
            return False

        # Compare target temperature
        if self.__target_temperature == other.get_target_temperature():
            return True

        return False

    @staticmethod
    def validate_temperature(target_temperature: float) -> bool:
        """
        Validate the target temperature value for the thermostat
        Args:
            target_temperature (float): Target temperature value to validate
            
        Returns: True if the target temperature value is within the acceptable range, False otherwise
        """

        if target_temperature < Thermostat.__min_temperature:
            print(
                f"Target temperature value {target_temperature} is below acceptable limit. Minimum is {Thermostat.__min_temperature}.")
            return False

        if target_temperature > Thermostat.__max_temperature:
            print(
                f"Target temperature value {target_temperature} is above acceptable limit. Maximum is {Thermostat.__max_temperature}.")
            return False

        return True

    @staticmethod
    def get_min_temperature() -> float:
        """
        Get the minimum temperature of the thermostat
        Returns: Minimum temperature of the thermostat
        """
        return Thermostat.__min_temperature

    @staticmethod
    def get_max_temperature() -> float:
        """
        Get the maximum temperature of the thermostat
        Returns: Maximum temperature of the thermostat
        """
        return Thermostat.__max_temperature


if __name__ == "__main__":
    device1 = SmartDevice("devdedwd_dev", "location")
    print(device1)

    lamp = SmartLight("lampicka_dev", "location", True, 5)
    print(repr(lamp))
