from flask import Flask
from route.home import home_route
from route.tickets import ticket_route
app = Flask(__name__)

app.register_blueprint(home_route)
app.register_blueprint(ticket_route, url_prefix = "/tickets")


app.run(debug=True)