from typing import List

from dotenv import load_dotenv
from langchain.tools import tool

from utils.weather_info import WeatherForecastTool


class WeatherInfoTool:
    def __init__(self):
        load_dotenv()
        self.weather_service = WeatherForecastTool(None)
        self.weather_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        @tool
        def get_current_weather(city: str) -> str:
            """Get current weather for a city."""
            weather_data = self.weather_service.get_current_weather(city)
            if weather_data:
                temp = weather_data.get("main", {}).get("temp", "N/A")
                description = weather_data.get("weather", [{}])[0].get("description", "N/A")
                return f"Current weather in {city}: {temp} C, {description}"
            return f"Could not fetch weather for {city}"

        @tool
        def get_weather_forecast(city: str) -> str:
            """Get a weather forecast for a city."""
            forecast_data = self.weather_service.get_forecast_weather(city)
            if forecast_data and "list" in forecast_data:
                summary = [
                    f"{item['dt_txt'].split(' ')[0]}: {item['main']['temp']} C, {item['weather'][0]['description']}"
                    for item in forecast_data["list"]
                ]
                return f"Weather forecast for {city}:\n" + "\n".join(summary)
            return f"Could not fetch forecast for {city}"

        return [get_current_weather, get_weather_forecast]
