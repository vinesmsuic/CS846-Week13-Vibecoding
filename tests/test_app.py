import os
import sys

# Ensure the app module is discoverable
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from app import create_app, db
from app.models import User, Post, Like, Reply

@pytest.fixture
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def runner(app):
    return app.test_cli_runner()

# Helper function to create a user
def create_user(client, username, password, bio=""):
    return client.post("/register", data={"username": username, "password": password, "bio": bio})

# Helper function to log in a user
def login_user(client, username, password):
    return client.post("/login", data={"username": username, "password": password})

# Test profile creation
def test_profile_creation(client):
    response = create_user(client, "testuser", "password123", "Test bio")
    assert response.status_code == 302  # Redirect to login
    user = User.query.filter_by(username="testuser").first()
    assert user is not None
    assert user.bio == "Test bio"

# Test login
def test_login(client):
    create_user(client, "testuser", "password123")
    response = login_user(client, "testuser", "password123")
    assert response.status_code == 302  # Redirect to profile
    with client.session_transaction() as session:
        assert session.get("user_id") is not None

# Test invalid login
def test_invalid_login(client):
    response = login_user(client, "nonexistent", "wrongpassword")
    assert response.status_code == 200  # Stay on login page
    assert b"Invalid username or password." in response.data

# Test profile page
def test_profile_page(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    response = client.get("/profile/testuser")
    assert response.status_code == 200
    assert b"testuser's Profile" in response.data

# Test creating a post
def test_create_post(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    response = client.post("/post", data={"content": "Hello, world!"})
    assert response.status_code == 302  # Redirect to feed
    post = Post.query.filter_by(content="Hello, world!").first()
    assert post is not None

# Test post length limit
def test_post_length_limit(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    response = client.post("/post", data={"content": "x" * 281})
    assert response.status_code == 200  # Stay on feed
    assert b"Post must be between 1 and 280 characters." in response.data

# Test global feed ordering
def test_feed_ordering(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    client.post("/post", data={"content": "First post"})
    client.post("/post", data={"content": "Second post"})
    response = client.get("/")
    assert response.status_code == 200
    assert response.data.index(b"Second post") < response.data.index(b"First post")

# Test liking a post
def test_like_post(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    client.post("/post", data={"content": "Hello, world!"})
    post = Post.query.first()
    response = client.post(f"/like/{post.id}")
    assert response.status_code == 302  # Redirect to feed
    like = Like.query.filter_by(post_id=post.id).first()
    assert like is not None

# Test duplicate like prevention
def test_duplicate_like(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    client.post("/post", data={"content": "Hello, world!"})
    post = Post.query.first()
    client.post(f"/like/{post.id}")
    response = client.post(f"/like/{post.id}")
    assert response.status_code == 302  # Redirect to feed
    likes = Like.query.filter_by(post_id=post.id).count()
    assert likes == 1

# Test replying to a post
def test_reply_to_post(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    client.post("/post", data={"content": "Hello, world!"})
    post = Post.query.first()
    response = client.post(f"/reply/{post.id}", data={"content": "This is a reply."})
    assert response.status_code == 302  # Redirect to feed
    reply = Reply.query.filter_by(post_id=post.id).first()
    assert reply is not None
    assert reply.content == "This is a reply."

# Test replying to a reply
def test_reply_to_reply(client):
    create_user(client, "testuser", "password123")
    login_user(client, "testuser", "password123")
    client.post("/post", data={"content": "Hello, world!"})
    post = Post.query.first()
    client.post(f"/reply/{post.id}", data={"content": "This is a reply."})
    reply = Reply.query.first()
    response = client.post(f"/reply/{reply.id}", data={"content": "Nested reply."})
    assert response.status_code == 200  # Stay on feed
    assert b"Post not found." in response.data