
import streamlit as st
import sqlite3
import hashlib
import secrets
import joblib
from pathlib import Path
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="CyberSakhi Chat",
    page_icon="🛡️",
    layout="wide"
)

BASE = Path(__file__).resolve().parent
MODEL_DIR = BASE / "MODELS"
DB_PATH = BASE / "cybersakhi_v2.db"

# ---------------- PROFESSIONAL DESIGN ----------------

st.markdown("""

<style>
.stApp {
    background-color: #F5F7FB;
    color: #142D4E;
}

[data-testid="stSidebar"] {
    background-color: #142D4E;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.main-title {
    color: #142D4E !important;
    font-size: 34px;
    font-weight: 800;
}

.subtitle {
    color: #64748B !important;
    font-size: 15px;
}

/* Make Login and Create Account tab labels visible */
.stTabs button[data-baseweb="tab"] {
    color: #142D4E !important;
    background-color: #FFFFFF !important;
    opacity: 1 !important;
}

.stTabs button[data-baseweb="tab"] * {
    color: #142D4E !important;
    opacity: 1 !important;
    visibility: visible !important;
    font-weight: 700 !important;
}

.stTabs button[data-baseweb="tab"][aria-selected="true"] {
    color: #087F8C !important;
    border-bottom: 3px solid #087F8C !important;
}   
[data-testid="stForm"] {
    background: #FFFFFF !important;
    border: 1px solid #D9E2EC !important;
    border-radius: 14px !important;
    padding: 22px !important;
    box-shadow: 0 4px 15px rgba(20,45,78,0.08);
}

[data-testid="stForm"] label {
    color: #142D4E !important;
    font-weight: 600 !important;
}

[data-testid="stForm"] input {
    background: #FFFFFF !important;
    color: #142D4E !important;
    border: 1px solid #CBD5E1 !important;
}

[data-testid="stForm"] button {
    background: #087F8C !important;
    color: #FFFFFF !important;
}

.stTextInput input,
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #142D4E !important;
}

[data-testid="stCaptionContainer"] p {
    color: #000000 !important;
    text-align: center !important;
    font-size: 14px !important;
    font-weight: 600 !important;
}

.stButton button {
    border-radius: 9px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------------- DATABASE ----------------

def db():
    return sqlite3.connect(DB_PATH, timeout=15)

def setup_database():
    with db() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE COLLATE NOCASE,
            password_hash TEXT,
            created_at TEXT
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS connections (
            user_id INTEGER,
            friend_id INTEGER,
            UNIQUE(user_id, friend_id)
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS groups_chat (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            creator_id INTEGER
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS group_members (
            group_id INTEGER,
            user_id INTEGER,
            UNIQUE(group_id, user_id)
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_type TEXT,
            conversation_id TEXT,
            sender_id INTEGER,
            sender TEXT,
            message TEXT,
            risk TEXT,
            explanation TEXT,
            created_at TEXT
        )
        """)

setup_database()

# ---------------- LOAD AI MODELS ----------------

def load_model(filename):
    try:
        return joblib.load(MODEL_DIR / filename)
    except Exception:
        return None

cyber_model = load_model("cyberbullying_model.pkl")
cyber_vectorizer = load_model("cyberbullying_vectorizer.pkl")

sms_model = load_model("combined_sms_model.pkl")
sms_vectorizer = load_model("combined_sms_vectorizer.pkl")

email_model = load_model("email_spam_model.pkl")
email_vectorizer = load_model("email_spam_vectorizer.pkl")

# ---------------- AI MESSAGE ANALYSIS ----------------

def analyse_message(message):
    text = message.lower()
    # Basic Hindi bullying detection
    hindi_bullying_terms = [
        "बेकार", "बेवकूफ", "निकम्मा",
        "निकम्मी", "घटिया", "कोई तुम्हें पसंद नहीं करता"
    ]

    if any(term in text for term in hindi_bullying_terms):
        return "HIGH"
    sensitive_terms = [
        "bank details", "bank account", "account number",
        "card details", "credit card", "debit card",
        "otp", "one-time password", "password",
        "upi pin", "cvv", "payment details"
    ]

    action_terms = [
        "share", "send", "provide", "confirm",
        "verify", "update", "enter", "submit"
    ]

    # High risk: requests to share sensitive information
    if (any(x in text for x in sensitive_terms)
            and any(x in text for x in action_terms)):
        return "HIGH"

    # Cyberbullying detection
    if cyber_model and cyber_vectorizer:
        try:
            vector = cyber_vectorizer.transform([message])
            prediction = cyber_model.predict(vector)[0]

            if prediction == "bullying":
                return "HIGH"
        except Exception:
            pass

    # Spam detection
    for model, vectorizer in [
        (sms_model, sms_vectorizer),
        (email_model, email_vectorizer)
    ]:
        if model and vectorizer:
            try:
                vector = vectorizer.transform([message])
                if model.predict(vector)[0] == "spam":
                    return "REVIEW"
            except Exception:
                pass

    return "NORMAL"


def get_explanation(message, risk):
    text = message.lower()

    if risk == "HIGH":
        if any(x in text for x in [
            "otp", "one-time password", "password",
            "upi pin", "cvv", "bank account",
            "card details", "payment details"
        ]):
            return "This message asks for sensitive financial or account information. Never share your OTP, PIN or password."
        signals = [
            "stupid", "worthless", "useless",
            "waste of time", "nobody likes you",
            "nobody wants you", "not welcome",
            "stop talking", "nobody respects"
        ]

        for signal in signals:
            if signal in text:
                return f'This message contains potentially hurtful or insulting language: "{signal}".'

        return "The cyberbullying model detected language that may be hurtful or targeted."

    if risk == "REVIEW":
        if any(x in text for x in ["won", "winner", "free gift", "reward", "prize"]):
            return "This message uses a reward or prize offer that may encourage risky action."

        if any(x in text for x in ["bank details", "account", "payment", "verify"]):
            return "This message refers to account or payment information. Check the sender."

        return "The spam detection models identified potentially suspicious message patterns."

    return ""

# ---------------- PASSWORD SECURITY ----------------

def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()

    return salt + ":" + digest


def verify_password(password, stored):
    try:
        salt, old_hash = stored.split(":")
        return secrets.compare_digest(
            hash_password(password, salt).split(":")[1],
            old_hash
        )
    except Exception:
        return False

# ---------------- SESSION ----------------

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = None

# ---------------- LOGIN SCREEN ----------------
def authentication():
    st.markdown('<div class="main-title">🛡️ CyberSakhi Chat</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Connect freely. Communicate safely.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    login_col, register_col = st.columns(2)

    with login_col:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)

            if submitted:
                with db() as conn:
                    user = conn.execute(
                        "SELECT id, username, password_hash FROM users WHERE username=?",
                        (username.strip(),)
                    ).fetchone()

                if user and verify_password(password, user[2]):
                    st.session_state.user_id = user[0]
                    st.session_state.username = user[1]
                    st.rerun()
                else:
                    st.error("Incorrect username or password.")
    with register_col:
        with st.form("register_form"):
            new_username = st.text_input("Choose username")
            new_password = st.text_input("Create password", type="password")
            confirm_password = st.text_input("Confirm password", type="password")
            create = st.form_submit_button("Create account", use_container_width=True)

            if create:
                if len(new_username.strip()) < 3:
                    st.error("Username must contain at least 3 characters.")
                elif len(new_password) < 8:
                    st.error("Password must contain at least 8 characters.")
                elif new_password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    try:
                        with db() as conn:
                            conn.execute(
                                """INSERT INTO users
                                (username, password_hash, created_at)
                                VALUES (?, ?, ?)""",
                                (
                                    new_username.strip(),
                                    hash_password(new_password),
                                    datetime.now().isoformat()
                                )
                            )
                        st.success("Account created! Please log in.")
                    except sqlite3.IntegrityError:
                        st.error("This username is already registered.")

    st.caption("CyberSakhi AI | Digital Safety Through Intelligent Communication")



if st.session_state.user_id is None:
    authentication()
    st.stop()

# ---------------- MAIN APPLICATION ----------------

uid = st.session_state.user_id
username = st.session_state.username

st_autorefresh(interval=3000, key="message_refresh")

with st.sidebar:
    st.markdown("## 🛡️ CyberSakhi")
    st.caption("Your safer communication space")

    st.write(f"Welcome, **{username}**")

    section = st.radio(
        "Navigation",
        ["Messages", "Connect Users", "Groups", "Need Help"]
    )

    st.divider()

    language = st.selectbox(
        "Preferred language",
        ["English", "हिन्दी", "Hinglish"]
    )

    if st.button("Logout", use_container_width=True):
        st.session_state.user_id = None
        st.session_state.username = None
        st.rerun()

# ---------------- CONNECT USERS ----------------

if section == "Connect Users":
    st.markdown('<div class="main-title">Connect with People</div>',
                unsafe_allow_html=True)

    search_name = st.text_input("Search by username")

    if st.button("Connect"):
        with db() as conn:
            target = conn.execute(
                "SELECT id, username FROM users WHERE username=? COLLATE NOCASE",
                (search_name.strip(),)
            ).fetchone()

            if target is None:
                st.error("User not found.")
            elif target[0] == uid:
                st.warning("You cannot connect with yourself.")
            else:
                conn.execute(
                    "INSERT OR IGNORE INTO connections VALUES (?, ?)",
                    (uid, target[0])
                )
                conn.execute(
                    "INSERT OR IGNORE INTO connections VALUES (?, ?)",
                    (target[0], uid)
                )
                st.success(f"Connected with {target[1]}!")

    st.subheader("Your connections")

    with db() as conn:
        contacts = conn.execute("""
            SELECT users.id, users.username
            FROM connections
            JOIN users ON users.id = connections.friend_id
            WHERE connections.user_id=?
        """, (uid,)).fetchall()

    if contacts:
        for contact in contacts:
            st.write("👤", contact[1])
    else:
        st.info("No connections yet. Search for a username.")

# ---------------- PRIVATE MESSAGES ----------------

elif section == "Messages":
    st.markdown('<div class="main-title">Messages</div>',
                unsafe_allow_html=True)
    st.caption("Your private conversations")

    with db() as conn:
        contacts = conn.execute("""
            SELECT users.id, users.username
            FROM connections
            JOIN users ON users.id=connections.friend_id
            WHERE connections.user_id=?
            ORDER BY users.username
        """, (uid,)).fetchall()

    if not contacts:
        st.info("Connect with another user to start chatting.")
        st.stop()

    contact_map = {x[1]: x[0] for x in contacts}

    selected = st.selectbox("Choose a conversation", list(contact_map.keys()))
    other_id = contact_map[selected]

    conversation_id = "_".join(map(str, sorted([uid, other_id])))

    st.markdown(f"### Conversation with {selected}")

    with db() as conn:
        messages = conn.execute("""
            SELECT sender, message, risk, explanation, created_at
            FROM messages
            WHERE conversation_type='private'
            AND conversation_id=?
            ORDER BY id DESC LIMIT 100
        """, (conversation_id,)).fetchall()

    for sender, message, risk, explanation, created in reversed(messages):
        st.caption(f"{sender} · {created}")

        if risk == "HIGH":
            st.error("🔴 HIGH RISK — Review this message")
            st.markdown(f"**{message}**")
            st.caption("Why flagged: " + explanation)

        elif risk == "REVIEW":
            st.warning("🟡 NEEDS REVIEW — Be cautious")
            st.markdown(f"**{message}**")
            st.caption("Why flagged: " + explanation)

        else:
            st.markdown(f"**{sender}:** {message}")

    with st.form("private_message", clear_on_submit=True):
        message = st.text_area("Write a message", max_chars=1000)
        send = st.form_submit_button("Send message")

        if send:
            if message.strip():
                risk = analyse_message(message.strip())
                explanation = get_explanation(message, risk)

                with db() as conn:
                    conn.execute("""
                        INSERT INTO messages
                        (conversation_type, conversation_id, sender_id,
                        sender, message, risk, explanation, created_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        "private", conversation_id, uid,
                        username, message.strip(), risk, explanation,
                        datetime.now().strftime("%d %b %I:%M %p")
                    ))

                st.rerun()
            else:
                st.warning("Please enter a message.")

# ---------------- GROUP CHAT ----------------

elif section == "Groups":
    st.markdown('<div class="main-title">Group Conversations</div>',
                unsafe_allow_html=True)

    with db() as conn:
        contacts = conn.execute("""
            SELECT users.id, users.username
            FROM connections
            JOIN users ON users.id=connections.friend_id
            WHERE connections.user_id=?
        """, (uid,)).fetchall()

    with st.expander("Create a new group"):
        group_name = st.text_input("Group name")
        selected_members = st.multiselect(
            "Add connected users",
            options=[x[0] for x in contacts]
        )

        if st.button("Create group"):
            if group_name.strip():
                with db() as conn:
                    cursor = conn.execute(
                        "INSERT INTO groups_chat (name, creator_id) VALUES (?, ?)",
                        (group_name.strip(), uid)
                    )
                    group_id = cursor.lastrowid

                    conn.execute(
                        "INSERT INTO group_members VALUES (?, ?)",
                        (group_id, uid)
                    )

                    for member_id in selected_members:
                        conn.execute(
                            "INSERT OR IGNORE INTO group_members VALUES (?, ?)",
                            (group_id, member_id)
                        )

                st.success("Group created!")
                st.rerun()
            else:
                st.warning("Enter a group name.")

    with db() as conn:
        groups = conn.execute("""
            SELECT groups_chat.id, groups_chat.name
            FROM groups_chat
            JOIN group_members
            ON groups_chat.id=group_members.group_id
            WHERE group_members.user_id=?
        """, (uid,)).fetchall()

    if groups:
        group_map = {x[1]: x[0] for x in groups}
        chosen_group = st.selectbox("Choose group", list(group_map.keys()))
        group_id = group_map[chosen_group]

        with db() as conn:
            messages = conn.execute("""
                SELECT sender, message, risk, explanation, created_at
                FROM messages
                WHERE conversation_type='group'
                AND conversation_id=?
                ORDER BY id DESC LIMIT 100
            """, (str(group_id),)).fetchall()

        st.subheader(chosen_group)

        for sender, message, risk, explanation, created in reversed(messages):
            st.caption(f"{sender} · {created}")

            if risk == "HIGH":
                st.error("🔴 HIGH RISK")
                st.markdown(f"**{message}**")
                st.caption(explanation)
            elif risk == "REVIEW":
                st.warning("🟡 NEEDS REVIEW")
                st.markdown(f"**{message}**")
                st.caption(explanation)
            else:
                st.markdown(f"**{sender}:** {message}")

        with st.form("group_message", clear_on_submit=True):
            message = st.text_area("Write to group", max_chars=1000)
            send = st.form_submit_button("Send to group")

            if send and message.strip():
                risk = analyse_message(message)
                explanation = get_explanation(message, risk)

                with db() as conn:
                    conn.execute("""
                        INSERT INTO messages
                        (conversation_type, conversation_id, sender_id,
                        sender, message, risk, explanation, created_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        "group", str(group_id), uid, username,
                        message.strip(), risk, explanation,
                        datetime.now().strftime("%d %b %I:%M %p")
                    ))
                st.rerun()
    else:
        st.info("Create a group to start a group conversation.")

# ---------------- SAFETY ASSISTANT ----------------

elif section == "Need Help":
    st.markdown(
        '<div class="main-title">CyberSakhi AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Share what happened. CyberSakhi can suggest basic safety steps."
    )

    if "safety_guidance" not in st.session_state:
        st.session_state.safety_guidance = None

    situation = st.text_area(
        "Describe your situation",
        placeholder="For example: Someone is repeatedly sending unwanted messages..."
    )

    if st.button("Get safety guidance"):
        if not situation.strip():
            st.warning("Please describe your situation.")
        else:
            text = situation.lower()

            if any(x in text for x in ["threat", "blackmail", "danger"]):
                st.session_state.safety_guidance = (
                    "urgent",
                    """
1. Prioritise your immediate safety.
2. Avoid engaging with threatening messages.
3. Preserve relevant evidence safely.
4. Tell a trusted person.
5. Contact appropriate local authorities if necessary.
"""
                )

            elif any(x in text for x in ["abuse", "harass", "bully", "unwanted"]):
                st.session_state.safety_guidance = (
                    "general",
                    """
1. Save relevant messages.
2. Consider blocking the account.
3. Report the behaviour on the platform.
4. Talk to someone you trust.
"""
                )

            elif any(x in text for x in ["otp", "password", "bank", "payment"]):
                st.session_state.safety_guidance = (
                    "general",
                    """
1. Never share your OTP, PIN or password.
2. Do not open suspicious links.
3. Contact your bank through its official channel if needed.
4. Change compromised credentials.
"""
                )

            else:
                st.session_state.safety_guidance = (
                    "general",
                    """
1. Do not rush into responding.
2. Review the situation carefully.
3. Preserve relevant information.
4. Ask a trusted person for support if needed.
"""
                )

    if st.session_state.safety_guidance:
        guidance_type, guidance_text = st.session_state.safety_guidance

        st.subheader("Suggested safety steps")

        if guidance_type == "urgent":
            st.warning("This situation may need urgent attention.")
        else:
            st.info("Here are some possible steps:")

        st.markdown(guidance_text)

        st.caption(
            "CyberSakhi provides general guidance, not professional or emergency services."
        )


# ---------------- FOOTER ----------------

st.divider()
st.caption(
    "CyberSakhi Chat | AI-powered digital safety prototype | "
    "AI predictions can be incorrect. Please use your judgement."
)
