from flask import Flask, render_template
from services.overwatch_api import OverwatchAPI

api = OverwatchAPI()

def init_app(app):

    # HOME
    @app.route("/")
    def home():
        return render_template("home.html")

    # MENUS
    @app.route("/menu")
    @app.route("/menu/heroes")
    def heroes_menu():
        heroes = api.get_heroes()

        return render_template(
            "menu.html",
            menu_type="heroes",
            items=heroes
        )


    @app.route("/menu/maps")
    def maps_menu():
        maps = api.get_maps()

        return render_template(
            "menu.html",
            menu_type="maps",
            items=maps
        )


    @app.route("/menu/gamemodes")
    def gamemodes_menu():
        gamemodes = api.get_gamemodes()

        return render_template(
            "menu.html",
            menu_type="gamemodes",
            items=gamemodes
        )


    # INFORMAÇÕES
    @app.route("/hero/<hero_key>")
    def hero(hero_key):
        hero_data = api.get_hero(hero_key)

        if not hero_data:
            return "Herói não encontrado", 404

        return render_template(
            "hero.html",
            hero=hero_data
        )


    @app.route("/map/<map_key>")
    def map_info(map_key):
        map_data = api.get_map(map_key)

        if not map_data:
            return "Mapa não encontrado", 404

        return render_template(
            "map.html",
            map=map_data
        )


    @app.route("/gamemode/<gamemode_key>")
    def gamemode(gamemode_key):
        gamemode_data = api.get_gamemode(gamemode_key)

        if not gamemode_data:
            return "Modo de jogo não encontrado", 404

        return render_template(
            "gamemode.html",
            gamemode=gamemode_data
        )