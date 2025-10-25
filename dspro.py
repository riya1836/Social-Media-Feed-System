import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

# ==================== DATA STRUCTURES ====================

class User:
    def __init__(self, userId, username, password, bio):
        self.userId = userId
        self.username = username
        self.password = password
        self.bio = bio
        self.followerCount = 0
        self.followingCount = 0

class Post:
    def __init__(self, postId, userId, content):
        self.postId = postId
        self.userId = userId
        self.content = content
        self.timestamp = datetime.now().strftime("%d-%m-%Y %H:%M")
        self.likes = 0
        self.commentCount = 0

class Like:
    def __init__(self, likeId, postId, userId):
        self.likeId = likeId
        self.postId = postId
        self.userId = userId

class Comment:
    def __init__(self, commentId, postId, userId, text):
        self.commentId = commentId
        self.postId = postId
        self.userId = userId
        self.text = text
        self.timestamp = datetime.now().strftime("%d-%m-%Y %H:%M")

class Follow:
    def __init__(self, followId, followerId, followingId):
        self.followId = followId
        self.followerId = followerId
        self.followingId = followingId

# ==================== GLOBAL VARIABLES ====================

users = []
posts = []
likes = []
comments = []
follows = []
currentUser = None

userIdCounter = 1
postIdCounter = 1
likeIdCounter = 1
commentIdCounter = 1
followIdCounter = 1

# ==================== USER MANAGEMENT FUNCTIONS ====================

def registerUser(username, password, bio):
    global userIdCounter, users
    if any(u.username == username for u in users):
        messagebox.showerror("Error", "Username already taken!")
        return False
    newUser = User(userIdCounter, username, password, bio)
    userIdCounter += 1
    users.append(newUser)
    messagebox.showinfo("Success", "Registration Successful!")
    return True

def loginUser(username, password):
    global currentUser
    for user in users:
        if user.username == username and user.password == password:
            currentUser = user
            return True
    messagebox.showerror("Error", "Invalid Credentials!")
    return False

def getUserById(userId):
    for user in users:
        if user.userId == userId:
            return user
    return None

def getUserByUsername(username):
    for user in users:
        if user.username == username:
            return user
    return None

def logoutUser():
    global currentUser
    currentUser = None

# ==================== POST MANAGEMENT FUNCTIONS ====================

def createPost(content):
    global postIdCounter, posts
    if not content.strip():
        messagebox.showerror("Error", "Post content cannot be empty!")
        return False
    newPost = Post(postIdCounter, currentUser.userId, content)
    postIdCounter += 1
    posts.append(newPost)
    messagebox.showinfo("Success", "Post created successfully!")
    return True

def getPostById(postId):
    for post in posts:
        if post.postId == postId:
            return post
    return None

def deletePost(postId):
    global posts, likes, comments
    post = getPostById(postId)
    if not post:
        messagebox.showerror("Error", "Post not found!")
        return False
    if post.userId != currentUser.userId:
        messagebox.showerror("Error", "You can only delete your own posts!")
        return False
    posts = [p for p in posts if p.postId != postId]
    likes = [l for l in likes if l.postId != postId]
    comments = [c for c in comments if c.postId != postId]
    messagebox.showinfo("Success", "Post deleted successfully!")
    return True

def getUserPosts(userId):
    return [p for p in posts if p.userId == userId]

# ==================== LIKE SYSTEM FUNCTIONS ====================

def hasUserLikedPost(userId, postId):
    return any(l.userId == userId and l.postId == postId for l in likes)

def likePost(postId):
    global likeIdCounter, likes, posts
    post = getPostById(postId)
    if not post:
        messagebox.showerror("Error", "Post not found!")
        return False
    if hasUserLikedPost(currentUser.userId, postId):
        messagebox.showerror("Error", "You have already liked this post!")
        return False
    newLike = Like(likeIdCounter, postId, currentUser.userId)
    likeIdCounter += 1
    likes.append(newLike)
    post.likes += 1
    messagebox.showinfo("Success", "Post liked successfully!")
    return True

def unlikePost(postId):
    global likes
    post = getPostById(postId)
    if not post:
        messagebox.showerror("Error", "Post not found!")
        return False
    like = next((l for l in likes if l.postId == postId and l.userId == currentUser.userId), None)
    if not like:
        messagebox.showerror("Error", "You haven't liked this post!")
        return False
    likes.remove(like)
    post.likes -= 1
    messagebox.showinfo("Success", "Post unliked successfully!")
    return True

def getPostLikes(postId):
    return [l for l in likes if l.postId == postId]

# ==================== COMMENT SYSTEM FUNCTIONS ====================

def addComment(postId, text):
    global commentIdCounter, comments
    if not text.strip():
        messagebox.showerror("Error", "Comment cannot be empty!")
        return False
    post = getPostById(postId)
    if not post:
        messagebox.showerror("Error", "Post not found!")
        return False
    newComment = Comment(commentIdCounter, postId, currentUser.userId, text)
    commentIdCounter += 1
    comments.append(newComment)
    post.commentCount += 1
    messagebox.showinfo("Success", "Comment added successfully!")
    return True

def deleteComment(commentId):
    global comments
    comment = next((c for c in comments if c.commentId == commentId), None)
    if not comment:
        messagebox.showerror("Error", "Comment not found!")
        return False
    if comment.userId != currentUser.userId:
        messagebox.showerror("Error", "You can only delete your own comments!")
        return False
    post = getPostById(comment.postId)
    if post:
        post.commentCount -= 1
    comments.remove(comment)
    messagebox.showinfo("Success", "Comment deleted successfully!")
    return True

def getPostComments(postId):
    return [c for c in comments if c.postId == postId]

# ==================== FOLLOW SYSTEM FUNCTIONS ====================

def isFollowing(followerId, followingId):
    return any(f.followerId == followerId and f.followingId == followingId for f in follows)

def followUser(targetUsername):
    global followIdCounter, follows
    targetUser = getUserByUsername(targetUsername)
    if not targetUser:
        messagebox.showerror("Error", "User not found!")
        return False
    if targetUser.userId == currentUser.userId:
        messagebox.showerror("Error", "You cannot follow yourself!")
        return False
    if isFollowing(currentUser.userId, targetUser.userId):
        messagebox.showerror("Error", f"You are already following @{targetUsername}!")
        return False
    newFollow = Follow(followIdCounter, currentUser.userId, targetUser.userId)
    followIdCounter += 1
    follows.append(newFollow)
    currentUser.followingCount += 1
    targetUser.followerCount += 1
    messagebox.showinfo("Success", f"You are now following @{targetUsername}!")
    return True

def unfollowUser(targetUsername):
    global follows
    targetUser = getUserByUsername(targetUsername)
    if not targetUser:
        messagebox.showerror("Error", "User not found!")
        return False
    follow = next((f for f in follows if f.followerId == currentUser.userId and f.followingId == targetUser.userId), None)
    if not follow:
        messagebox.showerror("Error", f"You are not following @{targetUsername}!")
        return False
    follows.remove(follow)
    currentUser.followingCount -= 1
    targetUser.followerCount -= 1
    messagebox.showinfo("Success", f"You unfollowed @{targetUsername}!")
    return True

def getFollowers():
    return [f for f in follows if f.followingId == currentUser.userId]

def getFollowing():
    return [f for f in follows if f.followerId == currentUser.userId]

def getPersonalFeed():
    return [p for p in posts if p.userId == currentUser.userId or isFollowing(currentUser.userId, p.userId)]

# ==================== GUI CLASS ====================

class SocialMediaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Social Media Platform")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        self.show_login_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ==================== LOGIN & REGISTER ====================

    def show_login_page(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(expand=True)

        ttk.Label(frame, text="Social Media Platform", font=("Arial", 24, "bold")).pack(pady=10)
        ttk.Label(frame, text="Login", font=("Arial", 16, "bold")).pack(pady=10)

        ttk.Label(frame, text="Username:").pack()
        username_entry = ttk.Entry(frame, width=30)
        username_entry.pack(pady=5)

        ttk.Label(frame, text="Password:").pack()
        password_entry = ttk.Entry(frame, show="*", width=30)
        password_entry.pack(pady=5)

        def login():
            if loginUser(username_entry.get(), password_entry.get()):
                self.show_main_menu()

        ttk.Button(frame, text="Login", command=login).pack(pady=10)
        ttk.Button(frame, text="Register", command=self.show_register_page).pack()

    def show_register_page(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(expand=True)

        ttk.Label(frame, text="Register", font=("Arial", 16, "bold")).pack(pady=10)

        ttk.Label(frame, text="Username:").pack()
        username_entry = ttk.Entry(frame, width=30)
        username_entry.pack(pady=5)

        ttk.Label(frame, text="Password:").pack()
        password_entry = ttk.Entry(frame, show="*", width=30)
        password_entry.pack(pady=5)

        ttk.Label(frame, text="Bio:").pack()
        bio_entry = ttk.Entry(frame, width=30)
        bio_entry.pack(pady=5)

        def register():
            if registerUser(username_entry.get(), password_entry.get(), bio_entry.get()):
                self.show_login_page()

        ttk.Button(frame, text="Register", command=register).pack(pady=10)
        ttk.Button(frame, text="Back to Login", command=self.show_login_page).pack()

    # ==================== MAIN MENU ====================

    def show_main_menu(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text=f"Welcome @{currentUser.username}", font=("Arial", 16, "bold")).pack(pady=10)

        button_frame = ttk.Frame(frame)
        button_frame.pack(fill="both", expand=True, pady=10)

        ttk.Button(button_frame, text="Create Post", command=self.show_create_post).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="View Feed", command=self.show_feed).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="View My Posts", command=self.show_my_posts).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="View Global Feed", command=self.show_global_feed).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="Search Users", command=self.show_search_users).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="View Profile", command=self.show_profile).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="View Followers", command=self.show_followers).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="View Following", command=self.show_following).pack(pady=5, fill="x")
        ttk.Button(button_frame, text="Logout", command=self.logout).pack(pady=5, fill="x")

    # ==================== CREATE POST ====================

    def show_create_post(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Create Post", font=("Arial", 16, "bold")).pack(pady=10)

        ttk.Label(frame, text="Post Content:").pack()
        content_text = scrolledtext.ScrolledText(frame, height=10, width=80)
        content_text.pack(pady=10)

        def post():
            if createPost(content_text.get("1.0", "end-1c")):
                self.show_main_menu()

        ttk.Button(frame, text="Post", command=post).pack(pady=5)
        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=5)

    # ==================== VIEW FEED ====================

    def show_feed(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Your Feed", font=("Arial", 16, "bold")).pack(pady=10)

        feed_posts = getPersonalFeed()
        if not feed_posts:
            ttk.Label(frame, text="No posts in your feed. Follow users to see their posts!").pack()
        else:
            canvas = tk.Canvas(frame)
            scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
            scrollable_frame = ttk.Frame(canvas)

            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )

            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)

            for post in feed_posts:
                author = getUserById(post.userId)
                post_frame = ttk.LabelFrame(scrollable_frame, text=f"@{author.username} | {post.timestamp}")
                post_frame.pack(fill="x", pady=10)

                ttk.Label(post_frame, text=post.content, wraplength=600).pack()
                ttk.Label(post_frame, text=f"Likes: {post.likes} | Comments: {post.commentCount}").pack()

                if post.userId == currentUser.userId:
                    ttk.Button(post_frame, text="Delete Post", command=lambda p=post.postId: self.delete_post_action(p)).pack(pady=5)

                ttk.Button(post_frame, text="Like", command=lambda p=post.postId: self.like_post_action(p)).pack(pady=5)
                ttk.Button(post_frame, text="View Comments", command=lambda p=post.postId: self.show_post_comments(p)).pack(pady=5)

            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=10)

    # ==================== VIEW MY POSTS ====================

    def show_my_posts(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="My Posts", font=("Arial", 16, "bold")).pack(pady=10)

        my_posts = getUserPosts(currentUser.userId)
        if not my_posts:
            ttk.Label(frame, text="You have no posts yet!").pack()
        else:
            for post in my_posts:
                post_frame = ttk.LabelFrame(frame, text=f"Post #{post.postId} | {post.timestamp}")
                post_frame.pack(fill="x", pady=10)

                ttk.Label(post_frame, text=post.content).pack()
                ttk.Label(post_frame, text=f"Likes: {post.likes} | Comments: {post.commentCount}").pack()
                ttk.Button(post_frame, text="Delete", command=lambda p=post.postId: self.delete_post_action(p)).pack(pady=5)

        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=10)

    # ==================== VIEW GLOBAL FEED ====================

    def show_global_feed(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Global Feed", font=("Arial", 16, "bold")).pack(pady=10)

        if not posts:
            ttk.Label(frame, text="No posts yet. Be the first to post!").pack()
        else:
            canvas = tk.Canvas(frame)
            scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
            scrollable_frame = ttk.Frame(canvas)

            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )

            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)

            for post in posts:
                author = getUserById(post.userId)
                post_frame = ttk.LabelFrame(scrollable_frame, text=f"@{author.username} | {post.timestamp}")
                post_frame.pack(fill="x", pady=10)

                ttk.Label(post_frame, text=post.content, wraplength=600).pack()
                ttk.Label(post_frame, text=f"Likes: {post.likes} | Comments: {post.commentCount}").pack()

                if post.userId == currentUser.userId:
                    ttk.Button(post_frame, text="Delete Post", command=lambda p=post.postId: self.delete_post_action(p)).pack(pady=5)

                ttk.Button(post_frame, text="Like", command=lambda p=post.postId: self.like_post_action(p)).pack(pady=5)
                ttk.Button(post_frame, text="View Comments", command=lambda p=post.postId: self.show_post_comments(p)).pack(pady=5)

            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=10)

    # ==================== SEARCH USERS ====================

    def show_search_users(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Search Users", font=("Arial", 16, "bold")).pack(pady=10)

        ttk.Label(frame, text="Username:").pack()
        search_entry = ttk.Entry(frame, width=30)
        search_entry.pack(pady=5)

        results_frame = ttk.Frame(frame)

        def search():
            results_frame.destroy()
            new_results_frame = ttk.Frame(frame)
            new_results_frame.pack(fill="both", expand=True, pady=10)

            search_term = search_entry.get().lower()
            found_users = [u for u in users if search_term in u.username.lower()]

            if not found_users:
                ttk.Label(new_results_frame, text="No users found.").pack()
            else:
                for user in found_users:
                    user_frame = ttk.LabelFrame(new_results_frame, text=f"@{user.username}")
                    user_frame.pack(fill="x", pady=5)

                    ttk.Label(user_frame, text=f"Bio: {user.bio}").pack()
                    ttk.Label(user_frame, text=f"Followers: {user.followerCount} | Following: {user.followingCount}").pack()

                    if user.userId != currentUser.userId:
                        if isFollowing(currentUser.userId, user.userId):
                            ttk.Button(user_frame, text="Unfollow", command=lambda u=user.username: self.unfollow_action(u)).pack(pady=5)
                        else:
                            ttk.Button(user_frame, text="Follow", command=lambda u=user.username: self.follow_action(u)).pack(pady=5)

        ttk.Button(frame, text="Search", command=search).pack(pady=5)
        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=5)

    # ==================== VIEW PROFILE ====================

    def show_profile(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="My Profile", font=("Arial", 16, "bold")).pack(pady=10)

        ttk.Label(frame, text=f"@{currentUser.username}", font=("Arial", 14)).pack()
        ttk.Label(frame, text=f"Bio: {currentUser.bio}").pack()
        ttk.Label(frame, text=f"Followers: {currentUser.followerCount} | Following: {currentUser.followingCount}").pack()
        ttk.Label(frame, text=f"Posts: {len(getUserPosts(currentUser.userId))}").pack()

        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=10)

    # ==================== VIEW FOLLOWERS ====================

    def show_followers(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Your Followers", font=("Arial", 16, "bold")).pack(pady=10)

        follower_list = getFollowers()
        if not follower_list:
            ttk.Label(frame, text="You have no followers yet.").pack()
        else:
            for follow in follower_list:
                follower = getUserById(follow.followerId)
                ttk.Label(frame, text=f"@{follower.username}").pack()

        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=10)

    # ==================== VIEW FOLLOWING ====================

    def show_following(self):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Following", font=("Arial", 16, "bold")).pack(pady=10)

        following_list = getFollowing()
        if not following_list:
            ttk.Label(frame, text="You are not following anyone yet.").pack()
        else:
            for follow in following_list:
                following_user = getUserById(follow.followingId)
                ttk.Label(frame, text=f"@{following_user.username}").pack()

        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=10)

    # ==================== VIEW POST COMMENTS ====================

    def show_post_comments(self, postId):
        self.clear_window()
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text=f"Comments for Post #{postId}", font=("Arial", 16, "bold")).pack(pady=10)

        post_comments = getPostComments(postId)
        if not post_comments:
            ttk.Label(frame, text="No comments yet.").pack()
        else:
            for comment in post_comments:
                author = getUserById(comment.userId)
                comment_frame = ttk.LabelFrame(frame, text=f"@{author.username} | {comment.timestamp}")
                comment_frame.pack(fill="x", pady=5)

                ttk.Label(comment_frame, text=comment.text).pack()

        ttk.Label(frame, text="Add Comment:").pack(pady=10)
        comment_entry = ttk.Entry(frame, width=80)
        comment_entry.pack(pady=5)

        def add_comment():
            if addComment(postId, comment_entry.get()):
                self.show_post_comments(postId)

        ttk.Button(frame, text="Post Comment", command=add_comment).pack(pady=5)
        ttk.Button(frame, text="Back", command=self.show_main_menu).pack(pady=5)

    # ==================== ACTION METHODS ====================

    def delete_post_action(self, postId):
        if deletePost(postId):
            self.show_feed()

    def like_post_action(self, postId):
        likePost(postId)

    def follow_action(self, username):
        followUser(username)

    def unfollow_action(self, username):
        unfollowUser(username)

    def logout(self):
        global currentUser
        logoutUser()
        self.show_login_page()

# ==================== MAIN ====================

if __name__ == "__main__":
    root = tk.Tk()
    app = SocialMediaApp(root)
    root.mainloop()