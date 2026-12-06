
import os
import pytest

from app import create_app, db


@pytest.fixture()
def app():

    database_url = os.getenv(
        "TEST_DATABASE_URL",
        "sqlite://"
    )

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": database_url,
        "SECRET_KEY": "test-secret"
    })

    with app.app_context():
        db.create_all()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()

import os
import pytest

from app import create_app, db


@pytest.fixture()
def app():

    database_url = os.getenv(
        "TEST_DATABASE_URL",
        "sqlite://"
    )

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": database_url,
        "SECRET_KEY": "test-secret"
    })

    with app.app_context():
        db.create_all()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()
