import requests
import streamlit as st

API = "http://127.0.0.1:8000"

st.set_page_config(page_title="IntelliMind AI", layout="wide")


# Backend-ku request anuppi reply-a vaanga
def call(method, path, **data):
    headers = {}
    if "token" in st.session_state:
        headers["Authorization"] = "Bearer " + st.session_state.token
    response = requests.request(method, API + path, headers=headers, **data)
    if not response.ok:
        st.error(response.text)
        st.stop()
    return response.json()


# Reply-a cards, tables-a kaatta
def show(reply):
    numbers = {}
    for name, value in reply.items():
        title = name.replace("_", " ").title()
        if isinstance(value, (int, float)):
            numbers[title] = value
        elif isinstance(value, dict):
            st.subheader(title)
            show(value)
        elif isinstance(value, list):
            st.subheader(title)
            st.dataframe(value)
        else:
            st.info(f"**{title}:** {value}")
    if numbers:
        columns = st.columns(len(numbers))
        for column, (title, value) in zip(columns, numbers.items()):
            column.metric(title, value, border=True)


def login_page():
    left, middle, right = st.columns([1, 2, 1])
    with middle:
        st.title(":material/school: IntelliMind AI")
        st.caption("Learn AI and try ML and NLP in one place")
        with st.container(border=True):
            email = st.text_input("Email")
            password = st.text_input("Password (8+ characters)", type="password")
            account = {"email": email, "password": password}

            if st.button("Login", type="primary", width="stretch"):
                reply = call("POST", "/api/auth/login", json=account)
                st.session_state.token = reply["access_token"]
                st.rerun()

            if st.button("Create account", width="stretch"):
                call("POST", "/api/auth/register", json=account)
                st.success("Account created. Now click Login.")


def courses_page():
    st.title("Courses")
    st.caption("Open a lesson, read it and mark it complete")
    for course in call("GET", "/api/courses"):
        with st.container(border=True):
            st.subheader(course["title"])
            st.write(course["description"])
            for lesson in course["lessons"]:
                with st.expander(lesson["title"]):
                    st.write(lesson["body"])
                    if st.button("Mark complete", key=lesson["id"]):
                        call("POST", "/api/progress/" + lesson["id"])
                        st.toast("Lesson completed")


def dashboard_page():
    st.title("Dashboard")
    data = call("GET", "/api/dashboard")
    col1, col2, col3 = st.columns(3)
    col1.metric("Completed lessons", f'{data["completed_lessons"]} / {data["total_lessons"]}', border=True)
    col2.metric("Progress", f'{data["progress_percent"]}%', border=True)
    col3.metric("Experiments", data["experiments"], border=True)
    st.progress(data["progress_percent"] / 100)


def ml_page():
    st.title("ML Train")
    file = st.file_uploader("CSV file", type="csv")
    target = st.text_input("Target column")
    task = st.selectbox("Task", ["classification", "regression"])
    if st.button("Train") and file:
        files = {"file": (file.name, file.getvalue())}
        form = {"target": target, "task": task}
        show(call("POST", "/api/ml/train", files=files, data=form))


def nlp_page():
    st.title("NLP")
    text = st.text_area("Text")
    if st.button("Analyze"):
        show(call("POST", "/api/nlp/analyze", json={"text": text}))


def similarity_page():
    st.title("Similarity")
    text_a = st.text_input("Sentence 1")
    text_b = st.text_input("Sentence 2")
    if st.button("Compare"):
        show(call("POST", "/api/embeddings/compare", json={"text_a": text_a, "text_b": text_b}))


def tutor_page():
    st.title("AI Tutor")
    question = st.text_input("Question")
    if st.button("Ask"):
        show(call("POST", "/api/tutor/ask", json={"question": question}))


def logout_page():
    del st.session_state.token
    st.rerun()


# Login aagala na login page mattum, aayirundha full menu
if "token" not in st.session_state:
    pages = [st.Page(login_page, title="Login", icon=":material/login:")]
else:
    pages = [
        st.Page(courses_page, title="Courses", icon=":material/menu_book:"),
        st.Page(dashboard_page, title="Dashboard", icon=":material/dashboard:"),
        st.Page(ml_page, title="ML Train", icon=":material/model_training:"),
        st.Page(nlp_page, title="NLP", icon=":material/article:"),
        st.Page(similarity_page, title="Similarity", icon=":material/compare_arrows:"),
        st.Page(tutor_page, title="AI Tutor", icon=":material/smart_toy:"),
        st.Page(logout_page, title="Logout", icon=":material/logout:"),
    ]

st.navigation(pages).run()