from typing import List

from dotenv import load_dotenv
from langchain.tools import tool

from utils.place_info_search import GooglePlaceSearchTool, TavilyPlaceSearchTool


class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        try:
            self.google_places_search = GooglePlaceSearchTool(None)
        except Exception:
            self.google_places_search = None
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        @tool
        def search_attractions(place: str) -> str:
            """Search attractions in a place."""
            if self.google_places_search is not None:
                try:
                    result = self.google_places_search.google_search_attractions(place)
                    if result:
                        return f"Attractions in {place}: {result}"
                except Exception:
                    pass
            return f"Attractions in {place}: {self.tavily_search.tavily_search_attractions(place)}"

        @tool
        def search_restaurants(place: str) -> str:
            """Search restaurants in a place."""
            if self.google_places_search is not None:
                try:
                    result = self.google_places_search.google_search_restaurants(place)
                    if result:
                        return f"Restaurants in {place}: {result}"
                except Exception:
                    pass
            return f"Restaurants in {place}: {self.tavily_search.tavily_search_restaurants(place)}"

        @tool
        def search_activities(place: str) -> str:
            """Search activities in a place."""
            if self.google_places_search is not None:
                try:
                    result = self.google_places_search.google_search_activity(place)
                    if result:
                        return f"Activities in {place}: {result}"
                except Exception:
                    pass
            return f"Activities in {place}: {self.tavily_search.tavily_search_activity(place)}"

        @tool
        def search_transportation(place: str) -> str:
            """Search transportation in a place."""
            if self.google_places_search is not None:
                try:
                    result = self.google_places_search.google_search_transportation(place)
                    if result:
                        return f"Transportation in {place}: {result}"
                except Exception:
                    pass
            return f"Transportation in {place}: {self.tavily_search.tavily_search_transportation(place)}"

        return [search_attractions, search_restaurants, search_activities, search_transportation]
