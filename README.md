# Socially – Social Media Web Application

Socially is a social media web application built with **Python and Streamlit**. It allows users to create accounts, share text and image posts, connect with other users, and interact through likes and comments.

**Live application:** https://getsocially.streamlit.app/  
**GitHub repository:** https://github.com/riya1836/Social-Media-Feed-System

---

## 1. Features

- **User accounts:** Register, log in, and log out.
- **User profiles:** View profile information, posts, followers, and following.
- **Create posts:** Publish text posts or posts with an image.
- **Home feed:** View posts from the logged-in user and followed accounts, ordered by newest first.
- **Explore:** Search for users and discover accounts.
- **Likes and comments:** Like or unlike posts, add comments, and manage your own content.
- **Follow system:** Follow and unfollow other users.
- **Post management:** Delete your own posts.
- **Account management:** Delete your account.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and data handling |
| Streamlit | Web interface and interactive components |
| Pillow (PIL) | Image handling support |
| `datetime` | Post and comment timestamps |
| `hashlib` | Password hashing |
| Git and GitHub | Version control and source code hosting |
| Streamlit Community Cloud | Application deployment |

## 3. Project Structure

```text
Social-Media-Feed-System/
│
├── socially/
│   ├── app.py             # Streamlit user interface
│   ├── core.py            # Application logic and data models
│   └── requirements.txt   # Python dependencies
│
├── .gitignore
└── README.md
```

## 4. System Architecture

```text
                 USER
                   |
                   v
        +-----------------------+
        |    Streamlit UI       |
        |       app.py          |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |   Session State       |
        | SocialMediaSystem     |
        |      instance         |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |   Application Logic   |
        |       core.py         |
        +-----------+-----------+
                    |
          +---------+----------+
          |         |          |
          v         v          v
       Users      Posts     Comments
          |         |          |
          +---------+----------+
                    |
                    v
            In-Memory Storage
```

The Streamlit interface in `app.py` calls methods from `core.py`. The core module defines the `User`, `Post`, and `Comment` classes and the `SocialMediaSystem` class, which handles registration, authentication, posts, interactions, follows, and feed generation.

Each Streamlit session initializes its own `SocialMediaSystem` instance through session state. The application currently stores data in memory rather than in a shared database.

## 5. Core Concepts and Algorithms

### Object-Oriented Programming

The application uses classes to represent its main entities:

- **User:** Stores account details, bio, followers, and following.
- **Post:** Stores the author, text, optional image, timestamp, likes, and comments.
- **Comment:** Stores the author, comment text, and timestamp.
- **SocialMediaSystem:** Manages users, posts, authentication, and social interactions.

### Data Structures Used

The current implementation primarily uses Python lists and class objects:

| Data structure | Where it is used | Purpose |
|---|---|---|
| List of `User` objects | `SocialMediaSystem.users` | Stores registered users |
| List of `Post` objects | `SocialMediaSystem.posts` | Stores posts |
| List of user IDs | `User.followers`, `User.following` | Maintains follower and following relationships |
| List of user IDs | `Post.likes` | Tracks users who liked a post |
| List of `Comment` objects | `Post.comments` | Stores comments belonging to a post |
| Class objects | `User`, `Post`, `Comment` | Groups related attributes for each application entity |
| Integer counters | ID counters in `SocialMediaSystem` | Generates sequential user, post, and comment IDs |

Lists are dynamic, ordered collections. They make the prototype straightforward to implement, but operations such as searching by ID and checking membership require linear scans. The current implementation does not use database tables, dictionaries, sets, queues, or trees for its core data storage.

### Algorithms and Operations

- **User search:** Linear search through the user list using a case-insensitive username match.
- **Feed generation:** Filters posts to include the current user's posts and posts from followed users.
- **Feed ordering:** Sorts the selected posts by timestamp in descending order so the newest posts appear first.
- **Like management:** Checks whether the current user's ID is already in a post's likes list, then adds or removes it.
- **Follow management:** Updates the follower and following lists of the two users.
- **Ownership checks:** Verifies post ownership before allowing a user to delete a post.

### Time Complexity

Let `U` be the number of users and `P` the number of posts.

| Operation | Approximate Time Complexity |
|---|---:|
| User search | O(U) |
| Find user by ID | O(U) |
| Find post by ID | O(P) |
| Generate personal feed | O(P + F log F), where F is the number of posts selected for the feed |
| Generate global feed | O(P log P) |
| Add a post | O(1) amortized list append |
| Like/follow membership checks | O(N), where N is the size of the relevant likes or relationship list |

These are complexity estimates for the current list-based implementation. They do not account for Streamlit rendering or image processing.

## 6. Run the Project Locally

### Prerequisites

- Python 3.9 or later
- pip
- Git (optional, for cloning the repository)

### Step 1: Clone the repository

```bash
git clone https://github.com/riya1836/Social-Media-Feed-System.git
cd Social-Media-Feed-System
```

Alternatively, download the repository as a ZIP file and extract it.

### Step 2: Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r socially/requirements.txt
```

### Step 4: Run the application

```bash
streamlit run socially/app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in a browser to use Socially.

## 7. Deployment

Socially is deployed using **Streamlit Community Cloud** and connected to the GitHub repository.

**Live application:** https://getsocially.streamlit.app/

The deployed app uses the following configuration:

| Setting | Value |
|---|---|
| Repository | `riya1836/Social-Media-Feed-System` |
| Branch | `main` |
| Main file | `socially/app.py` |

## 8. Current Limitations

- **In-memory storage:** Users, posts, likes, comments, and follow relationships are not saved to a persistent database. Data can be lost when the app restarts.
- **Session isolation:** Each Streamlit session has its own application instance. Users in separate sessions do not share a common feed or account database.
- **Authentication security:** Passwords are currently hashed using SHA-256 without a salt. This is not suitable for production authentication.
- **Image persistence:** Uploaded images are not stored in permanent cloud storage.
- **Scalability:** List-based storage and linear searches are suitable for a small prototype but are not designed for large-scale usage.

## 9. Future Scope

- Integrate a persistent database such as Firebase Firestore or PostgreSQL.
- Implement secure authentication and password hashing using a password-specific algorithm such as Argon2 or bcrypt.
- Add cloud image storage.
- Provide a shared feed and user data across sessions.
- Add notifications for likes, comments, and new followers.
- Add post editing, privacy controls, and reporting features.
- Improve search and feed performance with database indexing and pagination.
- Add automated tests and stronger input validation.

## 10. Conclusion

Socially demonstrates the development of an interactive social media application using Python and Streamlit. It brings together user management, object-oriented design, list-based data handling, feed filtering and sorting, and social interactions in one web application. The current deployment provides a working prototype, while persistent storage, stronger authentication, and scalability are the main areas for further development.

---

**Repository:** https://github.com/riya1836/Social-Media-Feed-System  
**Live Demo:** https://getsocially.streamlit.app/
