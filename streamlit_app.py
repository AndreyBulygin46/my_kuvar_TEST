import streamlit as st
import httpx

API_BASE = "http://localhost:8000"

if "access_token" not in st.session_state:
    st.session_state["access_token"] = None

st.set_page_config(page_title="Auth Demo", page_icon="🔐", layout="centered")

st.title("Демо авторизации (Streamlit + FastAPI)")

with st.sidebar:
    st.subheader("Сессия")
    if st.session_state["access_token"]:
        st.success("Вход выполнен")
        if st.button("Выйти"):
            st.session_state["access_token"] = None
            st.experimental_rerun()
    else:
        st.info("Вы не авторизованы")

mode = st.radio("Действие", options=["Регистрация", "Вход", "Профиль"], horizontal=True)

if mode == "Регистрация":
    with st.form("register_form"):
        email = st.text_input("Email")
        password = st.text_input("Пароль", type="password")
        submit = st.form_submit_button("Зарегистрироваться")
    if submit:
        if not email or not password:
            st.error("Введите email и пароль")
        else:
            try:
                r = httpx.post(f"{API_BASE}/register", json={"email": email, "password": password}, timeout=10.0)
                if r.status_code == 201:
                    st.success("Регистрация успешна. Теперь выполните вход.")
                else:
                    st.error(r.json().get("detail", "Ошибка регистрации"))
            except Exception as e:
                st.error(f"Ошибка соединения: {e}")

elif mode == "Вход":
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Пароль", type="password")
        submit = st.form_submit_button("Войти")
    if submit:
        try:
            r = httpx.post(f"{API_BASE}/login", json={"email": email, "password": password}, timeout=10.0)
            if r.status_code == 200:
                token = r.json().get("access_token")
                st.session_state["access_token"] = token
                st.success("Вход выполнен")
            else:
                st.error(r.json().get("detail", "Ошибка входа"))
        except Exception as e:
            st.error(f"Ошибка соединения: {e}")

elif mode == "Профиль":
    token = st.session_state["access_token"]
    if not token:
        st.warning("Сначала выполните вход")
    else:
        try:
            r = httpx.get(f"{API_BASE}/me", headers={"Authorization": f"Bearer {token}"}, timeout=10.0)
            if r.status_code == 200:
                me = r.json()
                st.json(me)
            else:
                st.error(r.json().get("detail", "Ошибка"))
        except Exception as e:
            st.error(f"Ошибка соединения: {e}")
