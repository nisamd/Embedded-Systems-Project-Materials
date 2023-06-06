from flask import Flask

app = Flask(__name__)

# Webpage that is shown when getting
# root page
root_webpage = """
<html>
    <head>
        <title> Simple Flask app! </title>
    </head>
    <body>
        <h1> Welcome to the Flask! </h1>
        <p> Hope you enjoy using Flask!! </p>
    </body>
</html>
"""

@app.route('/')
def hello():
    return root_webpage

if __name__ == '__main__':
    # run on local host with 8080 port
    # feel free to change it
    app.run("127.0.0.1", "8080") 
