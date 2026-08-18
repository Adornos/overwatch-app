import requests


class OverwatchAPI:

    BASE_URL = "https://overfast-api.tekrop.fr"
    LOCALE = "pt-br"

    def __init__(self):
        self.session = requests.Session()

    def _get(self, endpoint):
        response = self.session.get(
            f"{self.BASE_URL}{endpoint}",
            params={
                "locale": self.LOCALE
            }
        )

        response.raise_for_status()

        return response.json()

    # =========================
    # HEROES
    # =========================

    def get_heroes(self):
        return self._get("/heroes")

    def get_hero(self, hero_key):
        try:
            return self._get(f"/heroes/{hero_key}")
        except requests.HTTPError as error:
            if error.response.status_code == 404:
                return None

            raise

    # =========================
    # MAPS
    # =========================

    def get_maps(self):
        return self._get("/maps")

    def get_map(self, map_key):
        try:
            return self._get(f"/maps/{map_key}")
        except requests.HTTPError as error:
            if error.response.status_code == 404:
                return None

            raise

    # =========================
    # GAMEMODES
    # =========================

    def get_gamemodes(self):
        return self._get("/gamemodes")

    def get_gamemode(self, gamemode_key):
        try:
            return self._get(f"/gamemodes/{gamemode_key}")
        except requests.HTTPError as error:
            if error.response.status_code == 404:
                return None

            raise