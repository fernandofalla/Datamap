from flask import Blueprint
from controllers.controller import controller

route = Blueprint("route", __name__)

@route.route("/api/", methods=["GET"])
def home():
    return controller.home()