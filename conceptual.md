### Conceptual Exercise

Answer the following questions below:

- What are important differences between Python and JavaScript?
    Python is a general purpose language used on many server end systems.  JavaScript is more web browser based, but the additiona of node.js has allowed for server side scripting.  Syntax wise, Python uses indentations code blocks and is more striced with data typing.  Java script uses {} for code blocks.  Java was built with async programming in mind, where async was added later for Python.

- Given a dictionary like ``{"a": 1, "b": 2}``: , list two ways you
  can try to get a missing key (like "c") *without* your programming
  crashing.
    Use proper error handling like .get() and try: except. 
    dict.get("c") 
    will return None.
    try:
      value = dict["c"]
    except KeyError:
      value = None
    will also return None or any other value you set for except.

- What is a unit test?
    A unit test is an automated test that tests a small chunk of code like a function using specified inputs and expected outputs.

- What is an integration test?
    An integration test is a test that tests that different components of a program or multiple systems are working together.  Like checking if backend and frontend are communicating correctly.

- What is the role of web application framework, like Flask?
    They provide the foundation and tools needed to handle web requests, route URLs, and generate responses without having the devoloper manually handle those things.

- You can pass information to Flask either as a parameter in a route URL
  (like '/foods/pretzel') or using a URL query param (like
  'foods?type=pretzel'). How might you choose which one is a better fit
  for an application?
    The route parameter identifies a resource while query parameters is used to modify or filter a resource and define how it is returned.  If i need a static return, I would use route parameter.  If i need a flexible return with different variables as filters, I would use query parameters.

- How do you collect data from a URL placeholder parameter using Flask?
    You would define a placeholder in the route using <> like so:
      @app.route("/cars/<car>")

    You would then add a matching parameter in the route function like so:
      def get_car(car):
        return f"Check out this {car}"

- How do you collect data from the query string using Flask?
    You use the request.args object from Flask's request within a route.
    request.args.get("parameter_name")

- How do you collect data from the body of the request using Flask?
    You can either collect form data or JSON data.
    Form example:
    HTML
      <form method="GET" action="/cars">
        <input name="car">
      </form>
    
    Flask
    @app.route("/cars", method=["GET"])
    def get_car():
      car = request.form.get("car")
      return f"Here is the {car}"

    JSON example:
    JSON
    {
      "type": "car"
      "color": "red"
    }
    Flask:
    @app.route("/api/car", methods=["GET"])
    def get_car():
      data = reqest.get_json()
      type = data["type"]
      color = data["color"]
      return f"Its a {color} {type}"

- What is a cookie and what kinds of things are they commonly used for?
    It is data stored on the users browser that a website uses to remember information such as login sessions, preferences, shopping cart items, ect.

- What is the session object in Flask?
    It is a dictionary-like object used to store user-specific data between requests, typically implemented using secure cookies.

- What does Flask's `jsonify()` do?
    It converts Python data structures (like dictionaries or lists) into JSON and returns them as a properly formatted HTTP JSON response.
