from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .models import db, User, Post, Like, Reply
import logging

main_bp = Blueprint('main', __name__)

# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

@main_bp.route('/')
def index():
    posts = Post.query.order_by(Post.timestamp.desc()).all()
    return render_template('index.html', posts=posts)

@main_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        bio = request.form.get('bio', '')

        if not username or not password:
            logger.warning("Profile creation failed: Missing username or password.")
            flash('Username and password are required.', 'error')
            return redirect(url_for('main.register'))

        if User.query.filter_by(username=username).first():
            logger.warning(f"Profile creation failed: Username '{username}' already exists.")
            flash('Username already exists.', 'error')
            return redirect(url_for('main.register'))

        user = User(username=username, bio=bio)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        logger.info(f"New user registered: {username}")
        flash('Registration successful. Please log in.', 'success')
        return redirect(url_for('main.login'))

    return render_template('register.html')

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            logger.info(f"User logged in: {username}")
            flash('Login successful.', 'success')
            return redirect(url_for('main.profile', username=username))
        else:
            logger.warning(f"Login attempt failed for username: {username}")
            flash('Invalid username or password.', 'error')

    return render_template('login.html')

@main_bp.route('/profile/<username>')
def profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    posts = Post.query.filter_by(user_id=user.id).order_by(Post.timestamp.desc()).all()
    return render_template('profile.html', user=user, posts=posts)

@main_bp.route('/post', methods=['POST'])
def create_post():
    if 'user_id' not in session:
        logger.warning("Post creation attempt failed: User not logged in.")
        flash('You must be logged in to create a post.', 'error')
        return redirect(url_for('main.login'))

    content = request.form['content']
    if not content or len(content) > 280:
        logger.warning("Post creation failed: Invalid content length.")
        flash('Post must be between 1 and 280 characters.', 'error')
        return redirect(url_for('main.index'))

    user = User.query.get(session['user_id'])
    post = Post(content=content, user=user)
    db.session.add(post)
    db.session.commit()

    logger.info(f"New post created by user {user.username}: {content}")
    flash('Post created successfully.', 'success')
    return redirect(url_for('main.index'))

@main_bp.route('/logout')
def logout():
    session.pop('user_id', None)
    logger.info("User logged out.")
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))

@main_bp.route('/like/<int:post_id>', methods=['POST'])
def like_post(post_id):
    if 'user_id' not in session:
        flash('You must be logged in to like a post.', 'error')
        return redirect(url_for('main.login'))

    user_id = session['user_id']
    post = Post.query.get(post_id)
    if not post:
        flash('Post not found.', 'error')
        return redirect(url_for('main.index'))

    existing_like = Like.query.filter_by(user_id=user_id, post_id=post_id).first()
    if existing_like:
        flash('You have already liked this post.', 'info')
        return redirect(url_for('main.index'))

    like = Like(user_id=user_id, post_id=post_id)
    db.session.add(like)
    db.session.commit()

    logger.info(f"User {user_id} liked post {post_id}")
    flash('Post liked successfully.', 'success')
    return redirect(url_for('main.index'))

@main_bp.route('/reply/<int:post_id>', methods=['POST'])
def reply_to_post(post_id):
    if 'user_id' not in session:
        flash('You must be logged in to reply to a post.', 'error')
        return redirect(url_for('main.login'))

    content = request.form['content']
    if not content or len(content) > 280:
        flash('Reply must be between 1 and 280 characters.', 'error')
        return redirect(url_for('main.index'))

    post = Post.query.get(post_id)
    if not post:
        flash('Post not found.', 'error')
        return redirect(url_for('main.index'))

    reply = Reply(user_id=session['user_id'], post_id=post_id, content=content)
    db.session.add(reply)
    db.session.commit()

    logger.info(f"User {session['user_id']} replied to post {post_id}: {content}")
    flash('Reply added successfully.', 'success')
    return redirect(url_for('main.index'))