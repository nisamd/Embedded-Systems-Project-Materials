from flask import Flask
from flask import redirect, request

app = Flask(__name__)

in_name = None

def gen_page():
    page = """
    <html>
        <head>
            <title> Simple Flask app! </title>
        </head>
        <body>
            <h1> Welcome to the Flask! </h1>
            <p> Enter your name: </p>
            <form action="/submit" method="post">
                <input type="text" name="name">
            </form>
    """
    if in_name:
        page += f"""
            <p> Hello {in_name}! Welcome </p>
        """
    page += """
        </body>
    </html>
    """
    return page

@app.route('/')
def hello():
    return gen_page()

@app.route('/submit', methods=['POST'])
def submit_name():
    global in_name
    user_name = request.form['name']
    print(f"Hello {user_name}")
    # update user name
    in_name = user_name
    return redirect("/", code=302)

if __name__ == '__main__':
    # run on local host with 8080 port
    # feel free to change it
    app.run("127.0.0.1", "8080") 
