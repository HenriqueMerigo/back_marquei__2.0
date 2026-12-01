import os

from flask import Flask

from funcionario.api_funcionario import funcionario_bp


def create_app(database=None):
    app = Flask(__name__)
    app.config["DATABASE"] = database or os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "marquei__2_0.db",
    )
    app.register_blueprint(funcionario_bp)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)