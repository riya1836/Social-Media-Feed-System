
import streamlit as st
from core import SocialMediaSystem


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Socially | Social Network",
    page_icon="S",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. SESSION STATE
# ==================================================

if "system" not in st.session_state:
    st.session_state.system = SocialMediaSystem()

if "flash_message" not in st.session_state:
    st.session_state.flash_message = None

system = st.session_state.system


# ==================================================
# 3. COLOR PALETTE
# ==================================================

BG = "#F6F2FA"
SIDEBAR = "#F0E9F6"
CARD = "#FFFFFF"
TEXT = "#30283A"
MUTED = "#89818F"
ACCENT = "#9270B5"
ACCENT_DARK = "#79549F"
LAVENDER = "#EDE4F5"
PINK = "#FCE8ED"
INPUT = "#FCFAFE"
BORDER = "#E9E0F0"
HEART_RED = "#E53958"


# ==================================================
# 4. CUSTOM CSS
# ==================================================

st.html(f"""
<style>

.stApp {{
    background-color: {BG};
    color: {TEXT};
}}

.block-container {{
    max-width: 1400px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

/* Sidebar */

[data-testid="stSidebar"] {{
    background-color: {SIDEBAR};
    border-right: 1px solid {BORDER};
}}

[data-testid="stSidebar"] [data-testid="stSidebarHeader"] {{
    position: relative;
    height: 0 !important;
    min-height: 0 !important;
    margin-bottom: 0 !important;
    overflow: visible;
}}

[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] {{
    position: absolute;
    top: 16px;
    right: 12px;
    left: auto;
    z-index: 1;
}}

[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {{
    padding-top: 12px !important;
}}

[data-testid="stSidebar"] h1 {{
    margin-top: 0;
}}

/* Sidebar navigation buttons */

[data-testid="stSidebar"] [class*="st-key-nav_"] [data-testid="stButton"] button {{
    justify-content: flex-start !important;
    text-align: left !important;
    height: 42px;
    min-height: 42px;
}}

[data-testid="stSidebar"] [class*="st-key-nav_"] [data-testid="stButton"] button > div {{
    display: flex;
    align-items: center;
    justify-content: flex-start;
    width: 100%;
    gap: 0.55rem;
}}

[data-testid="stSidebar"] [class*="st-key-nav_"] [data-testid="stButton"] button p {{
    margin: 0;
    text-align: left;
}}

[data-testid="stSidebar"] [class*="st-key-nav_active_"] [data-testid="stButton"] button {{
    background-color: {ACCENT} !important;
    border: 1px solid {ACCENT} !important;
    border-radius: 10px !important;
    color: #FFFFFF !important;
}}

[data-testid="stSidebar"] [class*="st-key-nav_active_"] [data-testid="stButton"] button p,
[data-testid="stSidebar"] [class*="st-key-nav_active_"] [data-testid="stButton"] button span {{
    color: #FFFFFF !important;
}}

[data-testid="stSidebar"] [class*="st-key-nav_inactive_"] [data-testid="stButton"] button {{
    background-color: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    color: {TEXT} !important;
}}

[data-testid="stSidebar"] [class*="st-key-nav_inactive_"] [data-testid="stButton"] button p {{
    color: {TEXT} !important;
}}

[data-testid="stSidebar"] [class*="st-key-nav_inactive_"] [data-testid="stButton"] button span {{
    color: {ACCENT} !important;
}}

[data-testid="stSidebar"] [class*="st-key-nav_inactive_"] [data-testid="stButton"] button:hover {{
    background-color: {LAVENDER} !important;
    border-color: {LAVENDER} !important;
}}

/* Typography */

h1, h2, h3, h4, p, label {{
    color: {TEXT};
}}

/* Cards */

[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: {CARD};
    border: 1px solid {BORDER};
    border-radius: 18px;
    padding: 14px;
    margin-bottom: 16px;
    box-shadow: 0 4px 18px rgba(63, 42, 82, 0.045);
}}

/* Keep the feed calm and editorial, with Pinterest-like spacing. */
[data-testid="stImage"] img {{
    border-radius: 14px;
    object-fit: cover;
}}

[data-testid="stCaptionContainer"] p {{
    color: {MUTED} !important;
}}

/* Inputs */

.stTextInput input,
.stTextArea textarea {{
    background-color: {INPUT} !important;
    color: {TEXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 9px !important;
}}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {{
    color: {MUTED} !important;
    opacity: 1;
}}

/* General buttons */

.stButton button,
.stFormSubmitButton button {{
    border-radius: 9px !important;
    min-height: 40px;
    font-weight: 600 !important;
    transition: all 0.2s ease;
}}

/* Form buttons */

.stFormSubmitButton button {{
    background-color: {ACCENT} !important;
    color: white !important;
    border: 1px solid {ACCENT} !important;
}}

.stFormSubmitButton button:hover {{
    background-color: {ACCENT_DARK} !important;
    color: white !important;
}}

/* Post engagement and comments */
div[data-testid="stVerticalBlock"][class*="st-key-engagement_row_"] {{
    gap: 0 !important;
}}

div[class*="st-key-engagement_row_"] [data-testid="stElementContainer"] {{
    margin: 0 !important;
    padding: 0 !important;
}}

div[class*="st-key-engagement_row_"] [data-testid="stMarkdownContainer"]:has(hr.engagement-divider) {{
    margin-bottom: 0 !important;
}}

div[data-testid="stMarkdownContainer"] hr.engagement-divider {{
    margin: 12px 0 8px !important;
    padding: 0 !important;
}}

div[class*="st-key-like_control_"] [data-testid="stVerticalBlock"],
div[class*="st-key-like_control_"] [data-testid="stElementContainer"],
div[class*="st-key-like_control_"] [data-testid="stButton"] {{
    gap: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}}

div[class*="st-key-like_control_"] [data-testid="stButton"] button {{
    display: inline-flex !important;
    align-items: center !important;
    justify-content: flex-start !important;
    width: 30px !important;
    min-width: 30px !important;
    max-width: 30px !important;
    height: 30px !important;
    min-height: 30px !important;
    padding: 0 !important;
    margin: 0 !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: #E53958 !important;
    -webkit-text-fill-color: #E53958 !important;
}}

div[class*="st-key-like_control_"] [data-testid="stButton"] button p {{
    margin: 0 !important;
    padding: 0 !important;
    color: #E53958 !important;
    -webkit-text-fill-color: #E53958 !important;
    font-size: 24px !important;
    font-weight: 700 !important;
    line-height: 1 !important;
}}

div[class*="st-key-like_control_"] [data-testid="stButton"] button:hover,
div[class*="st-key-like_control_"] [data-testid="stButton"] button:focus,
div[class*="st-key-like_control_"] [data-testid="stButton"] button:active {{
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
    transform: scale(1.05);
}}

.engagement-inline-count {{
    display: flex;
    align-items: center;
    min-height: 30px;
    margin: 0 !important;
    padding: 0 !important;
    color: #6F6877;
    font-size: 12px;
    font-weight: 500;
    line-height: 1.2;
    white-space: nowrap;
}}

.engagement-divider {{
    height: 1px;
    margin: 0;
    border: 0;
    background: {BORDER};
}}

div[class*="st-key-comments_section_"] [data-testid="stVerticalBlock"] {{
    gap: 0.35rem !important;
}}

div[class*="st-key-comments_section_"] [data-testid="stExpander"] details {{
    border: 0 !important;
    background: transparent !important;
}}

div[class*="st-key-comments_section_"] [data-testid="stExpander"] summary {{
    min-height: 0 !important;
    padding: 0.2rem 0 !important;
    border: 0 !important;
    background: transparent !important;
    color: {ACCENT_DARK} !important;
    font-size: 12px !important;
}}

div[class*="st-key-comments_section_"] [data-testid="stExpander"] summary:hover {{
    background: transparent !important;
    color: {ACCENT} !important;
}}

div[class*="st-key-comments_section_"] [data-testid="stExpanderToggleIcon"] {{
    color: {ACCENT} !important;
}}

div[data-testid="stVerticalBlock"][class*="st-key-comment_item_"] {{
    gap: 0.1rem !important;
    padding: 0.45rem 0.6rem !important;
    border-radius: 9px;
    background: {LAVENDER};
}}

div[data-testid="stVerticalBlock"][class*="st-key-comment_item_"] > [data-testid="stHorizontalBlock"] {{
    gap: 0 !important;
}}

div[class*="st-key-comment_composer_"] [data-testid="stVerticalBlock"] {{
    gap: 0.35rem !important;
}}

div[class*="st-key-comment_composer_"] [data-testid="stTextInput"] input {{
    min-height: 34px !important;
    padding: 0.35rem 0.6rem !important;
    border-radius: 8px !important;
    border: 1px solid {BORDER} !important;
    outline: none !important;
    box-shadow: none !important;
}}

div[class*="st-key-comment_composer_"] [data-testid="stTextInput"] input:focus,
div[class*="st-key-comment_composer_"] [data-testid="stTextInput"] input:focus-visible {{
    border-color: {ACCENT} !important;
    outline: none !important;
    box-shadow: 0 0 0 2px rgba(146, 112, 181, 0.12) !important;
}}

div[class*="st-key-comment_composer_"] [data-testid="stTextInput"] [data-baseweb="input"]:focus-within {{
    border-color: {ACCENT} !important;
    outline: none !important;
    box-shadow: 0 0 0 2px rgba(146, 112, 181, 0.12) !important;
}}

div[class*="st-key-comment_composer_"] [data-testid="stTextInput"] [data-testid="InputInstructions"] {{
    display: none !important;
}}

div[class*="st-key-comment_composer_"] [data-testid="stFormSubmitButton"] button {{
    min-height: 32px !important;
    padding: 0.25rem 0.7rem !important;
    border-radius: 8px !important;
}}

/* Subtle interaction styling */
.stButton button {{
    transition: background-color .18s ease, transform .18s ease;
}}

/* Tabs */

.stTabs [data-baseweb="tab"] {{
    color: {MUTED};
    font-weight: 600;
}}

.stTabs [aria-selected="true"] {{
    color: {ACCENT} !important;
}}

.stTabs [data-baseweb="tab-highlight"] {{
    background-color: {ACCENT} !important;
}}

/* Metrics */

[data-testid="stMetric"] {{
    background-color: {LAVENDER};
    border-radius: 12px;
    padding: 12px;
}}

[data-testid="stMetricValue"] {{
    color: {ACCENT_DARK};
}}

/* Dividers */

hr {{
    border-color: {BORDER} !important;
}}

/* Images */

[data-testid="stImage"] img {{
    border-radius: 10px;
}}

/* Captions */

[data-testid="stCaptionContainer"] {{
    color: {MUTED} !important;
}}

</style>
""")


# ==================================================
# 5. FLASH MESSAGE
# ==================================================

def show_flash_message():

    message = st.session_state.pop(
        "flash_message",
        None
    )

    if message:
        st.success(message)


# ==================================================
# 6. HELPER FUNCTIONS
# ==================================================

def get_username(user_id):

    user = system.get_user_by_id(user_id)

    return user.username if user else "Unknown"


# ==================================================
# 7. POST DISPLAY
# ==================================================

def show_post(post):

    author = system.get_user_by_id(post.user_id)

    if author is None:
        return

    with st.container(border=True):

        # AUTHOR AND DELETE BUTTON
        author_col, spacer_col, delete_col = st.columns(
            [10, 1.5, 1],
            vertical_alignment="center"
        )

        with author_col:
            st.markdown(f"**{author.username}**")
            st.caption(
                post.timestamp.strftime("%d %b %Y · %I:%M %p")
            )

        with delete_col:
            if post.user_id == system.current_user.user_id:
                if st.button(
                    "Delete",
                    key=f"delete_post_{post.post_id}",
                    help="Delete this post"
                ):
                    success, message = system.delete_post(post.post_id)

                    if success:
                        st.toast("Post deleted!")
                    else:
                        st.error(message)

                    st.rerun()

        # POST CONTENT
        if post.content:
            st.write(post.content)

        if post.image:
            st.image(
                post.image,
                use_container_width=True
            )

        # LIKE AND COMMENT COUNTS — one compact horizontal engagement row
        liked = system.current_user.user_id in post.likes

        with st.container(key=f"engagement_row_{post.post_id}"):
            heart_col, counts_col = st.columns(
                [0.08, 0.92],
                gap="small",
                vertical_alignment="center"
            )

            with heart_col:
                with st.container(key=f"like_control_{post.post_id}"):
                    if st.button(
                        "♥" if liked else "♡",
                        key=f"like_{post.post_id}",
                        type="tertiary",
                        help="Unlike post" if liked else "Like post"
                    ):
                        system.toggle_like(post.post_id)
                        st.rerun()

            with counts_col:
                st.markdown(
                    f'<div style="display:flex; '
                    f'justify-content:flex-end; '
                    f'align-items:center; gap:32px; width:100%; '
                    f'color:#6F6877; font-size:12px; font-weight:500; '
                    f'line-height:1.2; white-space:nowrap;">'
                    f'<span>{len(post.likes)} likes</span>'
                    f'<span>{len(post.comments)} comments</span>'
                    f'</div>',
                    unsafe_allow_html=True
                )

            st.markdown(
                '<hr class="engagement-divider">',
                unsafe_allow_html=True
            )

            # COMMENTS
            with st.container(key=f"comments_section_{post.post_id}"):
                with st.expander("View comments"):

                    if not post.comments:
                        st.caption("No comments yet.")

                    for comment in list(post.comments):

                        with st.container(
                            key=f"comment_item_{post.post_id}_{comment.comment_id}"
                        ):
                            comment_col, action_col = st.columns(
                                [8, 1],
                                vertical_alignment="center"
                            )

                            with comment_col:
                                username = get_username(comment.user_id)
                                st.markdown(
                                    f"**{username}** — {comment.text}"
                                )
                                st.caption(
                                    comment.timestamp.strftime(
                                        "%d %b %Y · %I:%M %p"
                                    )
                                )

                            with action_col:
                                # Users can delete only their own comments.
                                if comment.user_id == system.current_user.user_id:
                                    if st.button(
                                        "Delete",
                                        key=(
                                            f"delete_comment_{post.post_id}_"
                                            f"{comment.comment_id}"
                                        )
                                    ):
                                        post.comments.remove(comment)
                                        st.toast("Comment deleted!")
                                        st.rerun()

                    # ADD COMMENT
                    with st.container(
                        key=f"comment_composer_{post.post_id}"
                    ):
                        with st.form(f"comment_form_{post.post_id}"):
                            comment_text = st.text_input(
                                "Add a comment",
                                key=f"comment_input_{post.post_id}"
                            )

                            submitted = st.form_submit_button("Post comment")

                            if submitted:
                                success, message = system.add_comment(
                                    post.post_id,
                                    comment_text
                                )

                                if success:
                                    st.toast("Comment added!")
                                else:
                                    st.error(message)

                                st.rerun()


# ==================================================
# 8. LOGIN AND REGISTRATION
# ==================================================

if system.current_user is None:

    st.markdown(
        '<h1 style="color:#9270B5; font-size:52px; '
        'font-weight:800; letter-spacing:-2px; '
        'margin-bottom:0;">socially.</h1>',
        unsafe_allow_html=True
    )

    st.caption(
        "A space for your everyday moments."
    )

    show_flash_message()

    st.write("")
    st.write("")

    left, right = st.columns(
        [1, 1],
        gap="large"
    )

    # LEFT PANEL

    with left:

        with st.container(border=True):

            st.caption("YOUR SOCIAL SPACE")

            st.write("")

            st.markdown("## Share your world.")

            st.markdown("## Find your people.")

            st.divider()

            st.write(
                "A place to express yourself, discover "
                "new perspectives and connect with "
                "people who share your interests."
            )

            st.write("")
            st.write("")

            st.markdown(
                "**CONNECT · SHARE · DISCOVER**"
            )

            st.caption(
                "A community for your everyday moments."
            )

    # RIGHT PANEL

    with right:

        with st.container(border=True):

            st.subheader("Welcome back.")

            st.caption(
                "Sign in or create an account to continue."
            )

            login_tab, register_tab = st.tabs(
                ["Sign in", "Create account"]
            )

            # LOGIN

            with login_tab:

                with st.form("login_form"):

                    username = st.text_input(
                        "Username",
                        placeholder="Your username"
                    )

                    password = st.text_input(
                        "Password",
                        type="password",
                        placeholder="Your password"
                    )

                    submitted = st.form_submit_button(
                        "Sign in",
                        use_container_width=True
                    )

                    if submitted:

                        success, message = system.login(
                            username,
                            password
                        )

                        if success:

                            st.session_state.flash_message = (
                                "Welcome back! "
                                "You have signed in successfully."
                            )

                            st.rerun()

                        else:

                            st.error(message)

            # REGISTRATION

            with register_tab:

                with st.form("register_form"):

                    new_username = st.text_input(
                        "Username",
                        placeholder="Choose a username"
                    )

                    new_password = st.text_input(
                        "Password",
                        type="password",
                        placeholder="Create a password"
                    )

                    bio = st.text_area(
                        "About you",
                        placeholder="Write a short introduction..."
                    )

                    submitted = st.form_submit_button(
                        "Create account",
                        use_container_width=True
                    )

                    if submitted:

                        success, message = system.register(
                            new_username,
                            new_password,
                            bio
                        )

                        if success:

                            st.success(
                                "Account created! Please sign in."
                            )

                        else:

                            st.error(message)

    st.stop()


# ==================================================
# 9. SIDEBAR NAVIGATION
# ==================================================

def set_selected_page(page_name):
    st.session_state.selected_page = page_name


with st.sidebar:

    st.markdown(
        '<h1 style="color:#9270B5; font-size:34px; '
        'font-weight:800;">socially.</h1>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Signed in as {system.current_user.username}"
    )

    st.divider()

    st.markdown("#### MENU")

    navigation_items = [
        ("Home Feed", "home", "home_feed"),
        ("Explore", "travel_explore", "explore"),
        ("Create Post", "add_box", "create_post"),
        ("My Profile", "person", "my_profile"),
    ]
    navigation_pages = [item[0] for item in navigation_items]

    if st.session_state.get("selected_page") not in navigation_pages:
        st.session_state.selected_page = "Home Feed"

    for label, icon, key in navigation_items:
        is_active = st.session_state.selected_page == label
        state_class = "active" if is_active else "inactive"
        with st.container(key=f"nav_{state_class}_{key}"):
            st.button(
                label,
                key=f"navigate_{key}",
                icon=f":material/{icon}:",
                use_container_width=True,
                on_click=set_selected_page,
                args=(label,)
            )

    page = st.session_state.selected_page

    st.divider()

    st.caption("CONNECT · SHARE · DISCOVER")

    if st.button(
        "Log out",
        use_container_width=True
    ):

        system.logout()

        st.session_state.flash_message = (
            "You have logged out successfully."
        )

        st.rerun()


# ==================================================
# 10. HOME FEED
# ==================================================

if page == "Home Feed":

    st.title("Your Feed")

    st.caption(
        "A little inspiration from your community."
    )

    show_flash_message()

    st.write("")

    feed = system.get_personal_feed()

    if not feed:

        st.info(
            "Your feed is empty. Create a post or follow "
            "people to get started."
        )

    else:

        for post in feed:
            show_post(post)


# ==================================================
# 11. EXPLORE USERS
# ==================================================

elif page == "Explore":

    st.title("Explore")

    st.caption(
        "Discover people and grow your community."
    )

    show_flash_message()

    st.write("")

    search = st.text_input(
        "Search users",
        placeholder="Enter a username..."
    )

    if search.strip():

        results = system.search_users(search)

        visible_users = [
            user for user in results
            if user.user_id != system.current_user.user_id
        ]

        if not visible_users:

            st.info("No other users found.")

        for user in visible_users:

            with st.container(border=True):

                st.subheader(user.username)

                st.write(
                    user.bio or "No bio available."
                )

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Posts",
                    len(system.get_user_posts(user.user_id))
                )

                col2.metric(
                    "Followers",
                    len(user.followers)
                )

                col3.metric(
                    "Following",
                    len(user.following)
                )

                if (
                    user.user_id
                    in system.current_user.following
                ):

                    if st.button(
                        "Unfollow",
                        key=f"unfollow_{user.user_id}"
                    ):

                        success, message = (
                            system.unfollow_user(user.user_id)
                        )

                        st.toast(message)
                        st.rerun()

                else:

                    if st.button(
                        "Follow",
                        key=f"follow_{user.user_id}"
                    ):

                        success, message = (
                            system.follow_user(user.user_id)
                        )

                        st.toast(message)
                        st.rerun()


# ==================================================
# 12. CREATE POST
# ==================================================

elif page == "Create Post":

    st.title("Create a post")

    st.caption(
        "Share something with your community."
    )

    show_flash_message()

    st.write("")

    # Keep the composer left-aligned and use the full content width,
    # matching the Explore page layout.
    with st.form("create_post_form", border=True):

        content = st.text_area(
            "What's on your mind?",
            placeholder="Write something...",
            height=140
        )

        uploaded_image = st.file_uploader(
            "Upload an image",
            type=["png", "jpg", "jpeg"]
        )

        submitted = st.form_submit_button(
            "Publish post",
            use_container_width=True
        )

        if submitted:

            image_data = (
                uploaded_image.getvalue()
                if uploaded_image
                else None
            )

            success, message = system.create_post(
                content,
                image_data
            )

            if success:
                st.session_state.flash_message = (
                    "Your post has been published successfully!"
                )
                st.rerun()
            else:
                st.error(message)


# ==================================================
# 13. MY PROFILE
# ==================================================

elif page == "My Profile":

    user = system.current_user

    st.title("My Profile")

    st.caption(
        "Your profile and shared moments."
    )

    show_flash_message()

    with st.container(border=True):

        st.markdown(f"## {user.username}")

        st.write(
            user.bio or "No bio added yet."
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Posts",
            len(system.get_user_posts(user.user_id))
        )

        col2.metric(
            "Followers",
            len(user.followers)
        )

        col3.metric(
            "Following",
            len(user.following)
        )

    st.write("")

    st.subheader("Your posts")

    my_posts = system.get_user_posts(user.user_id)

    if not my_posts:

        st.info(
            "You haven't shared any posts yet."
        )

    else:

        for post in reversed(my_posts):

            show_post(post)

    # ACCOUNT SETTINGS

    st.divider()

    with st.expander("Account Settings"):

        st.subheader("Delete Account")

        st.warning(
            "Deleting your account is permanent. "
            "Your posts, comments, likes and connections "
            "will also be deleted."
        )

        confirm_delete = st.checkbox(
            "I understand that this action cannot be undone.",
            key="confirm_account_deletion"
        )

        if st.button(
            "Permanently Delete Account",
            disabled=not confirm_delete
        ):

            # core.py does not define delete_account(), so perform
            # account cleanup using its existing in-memory data model.
            account_id = user.user_id

            # Remove this user's posts.
            system.posts = [
                post for post in system.posts
                if post.user_id != account_id
            ]

            # Remove this user's comments and likes from remaining posts.
            for post in system.posts:
                post.comments = [
                    comment for comment in post.comments
                    if comment.user_id != account_id
                ]
                post.likes = [
                    liked_user_id for liked_user_id in post.likes
                    if liked_user_id != account_id
                ]

            # Remove this user's relationships from all other users.
            for other_user in system.users:
                other_user.followers = [
                    follower_id for follower_id in other_user.followers
                    if follower_id != account_id
                ]
                other_user.following = [
                    following_id for following_id in other_user.following
                    if following_id != account_id
                ]

            # Remove the account and end the session.
            system.users = [
                existing_user for existing_user in system.users
                if existing_user.user_id != account_id
            ]
            system.current_user = None

            st.session_state.pop(
                "confirm_account_deletion",
                None
            )
            st.session_state.flash_message = (
                "Your account has been deleted successfully."
            )
            st.rerun()


# ==================================================
# END OF APPLICATION
# ==================================================
