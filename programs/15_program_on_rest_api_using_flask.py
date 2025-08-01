"""
Python for web development
    - Developing websites
    - Developing REST-API
    - Developing Microservices

Documentation:
1) https://pypi.org/project/Flask/
2) https://pypi.org/project/Django/
3) https://pypi.org/project/fastapi/
"""

"""
We have many frameworks for web development
like

flask # small framework for web development 
django #BIG/ MVT (Model View Template)
fastapi # small framework for web development

many more
"""

"""
We are discussing flask-framework for web development
- we can use flask-framework for developing websites
- we can use flask-framework for developing REST-API
- we can use flask-framework for developing Microservice
"""

"""
We are discussing on,
    How to use flask-framework for developing REST-API
"""

"""
Example to understand REST-API term:

    Suppose, we need to provide access to our database with others/public
    then how we can provide access to our database with others/public?

    One option we have is, we can create separate credentials like username, password,
    with the restricted permissions and we can share.
    
    This OPTION is very much limited to internal purpose ONLY
"""

"""
We got 2 solutions

1. SOAP: Simple Object Access Protocol
2. REST: REpresentational State Transfer

Both are called architectures/design/styles
Both tells how to provide access to others/public

Both tells to provide one MAIN-DOOR/INTERFACE to our application/DB
like
our-application/DB  <-- INTERFACE --> others/public
This INTERFACE is also called APPLICATION PROGRAMMING INTERFACE (API)

Both tells how to write such interface
"""

"""
REST came after SOAP
- REST is easy to implement and manage
- REST is popular
"""

"""
flask-framework is already implemented REST architecture
So, we no need to implement REST architecture,

WE just need to know, how to use flask-framework to
create REST-API
"""

"""
web server:
- flask as builtin webserver: We can use it only for development purpose.
for production, we have many production servers that we can use

- Few production server names are:
    https://wsgi.readthedocs.io/en/latest/frameworks.html
"""


# -----------------
# Create App
# -----------------
import flask
my_rest_api_app = flask.Flask("MyDBAPI")
##############################

# -----------------
# REST API END POINT: http://127.0.0.1:5000  This URL is mapped to route("/")
# -----------------
@my_rest_api_app.route("/")
def my_log_data_api_function():
    import sqlite3
    conn = sqlite3.connect("mydatabase.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM mytable")
    my_db_result = cur.fetchall()
    return flask.jsonify(my_db_result)
##############################



# -----------------
# Run Builtin Server
# -----------------
my_rest_api_app.run() # default: host="127.0.0.1" default: port=5000
# my_rest_api_app.run(host='', port='') # default: host="127.0.0.1" default: port=5000
##############################
