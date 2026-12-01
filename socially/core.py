from datetime import datetime
import hashlib


class User:
    def __init__(self, user_id, username, password, bio=""):
        self.user_id = user_id
        self.username = username
        self.password = hashlib.sha256(password.encode()).hexdigest()
        self.bio = bio
        self.followers = []
        self.following = []


class Post:
    def __init__(self, post_id, user_id, content, image=None):
        self.post_id = post_id
        self.user_id = user_id
        self.content = content
        self.image = image
        self.timestamp = datetime.now()
        self.likes = []
        self.comments = []


class Comment:
    def __init__(self, comment_id, user_id, text):
        self.comment_id = comment_id
        self.user_id = user_id
        self.text = text
        self.timestamp = datetime.now()


class SocialMediaSystem:
    def __init__(self):
        self.users = []
        self.posts = []
        self.current_user = None

        self.user_id_counter = 1
        self.post_id_counter = 1
        self.comment_id_counter = 1

    # USER REGISTRATION

    def register(self, username, password, bio=""):
        username = username.strip()

        if not username or not password:
            return False, "Username and password are required."

        if any(u.username.lower() == username.lower()
               for u in self.users):
            return False, "Username already exists."

        user = User(
            self.user_id_counter,
            username,
            password,
            bio
        )

        self.users.append(user)
        self.user_id_counter += 1

        return True, "Registration successful!"

    # USER LOGIN

    def login(self, username, password):
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        for user in self.users:
            if (user.username.lower() == username.lower()
                    and user.password == password_hash):
                self.current_user = user
                return True, "Login successful!"

        return False, "Invalid username or password."

    def logout(self):
        self.current_user = None

    # USER SEARCH

    def search_users(self, search_term):
        return [
            user for user in self.users
            if search_term.lower() in user.username.lower()
        ]

    def get_user_by_id(self, user_id):
        return next(
            (u for u in self.users if u.user_id == user_id),
            None
        )

    # POST MANAGEMENT

    def create_post(self, content, image=None):
        if not self.current_user:
            return False, "Please login first."

        if not content.strip() and image is None:
            return False, "Post cannot be empty."

        post = Post(
            self.post_id_counter,
            self.current_user.user_id,
            content.strip(),
            image
        )

        self.posts.append(post)
        self.post_id_counter += 1

        return True, "Post created successfully!"

    def delete_post(self, post_id):
        post = next(
            (p for p in self.posts if p.post_id == post_id),
            None
        )

        if not post:
            return False, "Post not found."

        if post.user_id != self.current_user.user_id:
            return False, "You can only delete your own posts."

        self.posts.remove(post)
        return True, "Post deleted successfully!"

    # LIKE MANAGEMENT

    def toggle_like(self, post_id):
        post = next(
            (p for p in self.posts if p.post_id == post_id),
            None
        )

        if not post:
            return False, "Post not found."

        user_id = self.current_user.user_id

        if user_id in post.likes:
            post.likes.remove(user_id)
            return True, "Post unliked."

        post.likes.append(user_id)
        return True, "Post liked!"

    # COMMENT MANAGEMENT

    def add_comment(self, post_id, text):
        text = text.strip()

        if not text:
            return False, "Comment cannot be empty."

        post = next(
            (p for p in self.posts if p.post_id == post_id),
            None
        )

        if not post:
            return False, "Post not found."

        comment = Comment(
            self.comment_id_counter,
            self.current_user.user_id,
            text
        )

        post.comments.append(comment)
        self.comment_id_counter += 1

        return True, "Comment added!"

    # FOLLOW MANAGEMENT

    def follow_user(self, target_id):
        target = self.get_user_by_id(target_id)

        if not target:
            return False, "User not found."

        if target == self.current_user:
            return False, "You cannot follow yourself."

        if target_id in self.current_user.following:
            return False, "Already following this user."

        self.current_user.following.append(target_id)
        target.followers.append(self.current_user.user_id)

        return True, "User followed!"

    def unfollow_user(self, target_id):
        target = self.get_user_by_id(target_id)

        if not target or target_id not in self.current_user.following:
            return False, "You are not following this user."

        self.current_user.following.remove(target_id)
        target.followers.remove(self.current_user.user_id)

        return True, "User unfollowed!"

    # FEED MANAGEMENT

    def get_personal_feed(self):
        if not self.current_user:
            return []

        following = self.current_user.following

        feed = [
            post for post in self.posts
            if post.user_id == self.current_user.user_id
            or post.user_id in following
        ]

        return sorted(
            feed,
            key=lambda p: p.timestamp,
            reverse=True
        )

    def get_global_feed(self):
        return sorted(
            self.posts,
            key=lambda p: p.timestamp,
            reverse=True
        )

    def get_user_posts(self, user_id):
        return [
            post for post in self.posts
            if post.user_id == user_id
        ]
