import urllib.request
import json
import urllib.error

# WMO Weather interpretation codes
WMO_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}

def fetch_weather(latitude: float = 29.7604, longitude: float = -95.3698) -> dict:
    """
    Fetches the current weather for a given latitude and longitude.
    
    Args:
        latitude (float): Latitude (default is Houston, TX).
        longitude (float): Longitude (default is Houston, TX).
        
    Returns:
        dict: A dictionary containing:
            - temperature (float or None): Current temperature in °C.
            - rain_expected (bool): True if rain/drizzle is currently falling/expected.
            - description (str): Short description of current weather.
            - available (bool): True if fetch was successful.
    """
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,precipitation,rain,weather_code"
    
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "WeatherPersonalAssistant/1.0"})
        # 5 seconds timeout to prevent blocking REPL
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.status != 200:
                return {
                    "temperature": None,
                    "rain_expected": False,
                    "description": "Weather service returned status code " + str(response.status),
                    "available": False
                }
            
            raw_body = response.read().decode('utf-8')
            data = json.loads(raw_body)
            
            current = data.get("current", {})
            temp = current.get("temperature_2m")
            precipitation = current.get("precipitation", 0.0)
            rain = current.get("rain", 0.0)
            code = current.get("weather_code", 0)
            
            description = WMO_CODES.get(code, "Unknown weather condition")
            
            # WMO codes representing rain/drizzle/thunderstorm with rain
            rain_codes = {51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82, 95, 96, 99}
            rain_expected = (rain > 0.0) or (precipitation > 0.0) or (code in rain_codes)
            
            return {
                "temperature": temp,
                "rain_expected": rain_expected,
                "description": description,
                "available": True
            }
            
    except Exception as e:
        return {
            "temperature": None,
            "rain_expected": False,
            "description": f"Weather API unavailable: {str(e)}",
            "available": False
        }
