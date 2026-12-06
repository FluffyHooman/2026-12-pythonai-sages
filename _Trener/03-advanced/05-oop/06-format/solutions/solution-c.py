class Temperature:
    def __init__(self, absolute):
        self.absolute = absolute

    def to_celsius(self):
        """Returns temperature to Celsius (°C)"""
        return self.absolute - 273.15

    def to_fahrenheit(self):
        """Returns temperature to Fahrenheit (°F)"""
        return (self.absolute - 273.15) * 9/5 + 32

    def to_kelvin(self):
        """Returns temperature to Kelvin (K)"""
        return self.absolute

    def __format__(self, unit):
        match unit:
            case 'C' | 'Celsius'    | 'celsius':    return f'{self.to_celsius():.1f} °C'
            case 'F' | 'Fahrenheit' | 'fahrenheit': return f'{self.to_fahrenheit():.1f} °F'
            case 'K' | 'Kelvin'     | 'kelvin':     return f'{self.to_kelvin():.1f} K'