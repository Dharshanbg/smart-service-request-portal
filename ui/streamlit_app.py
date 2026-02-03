import streamlit as st
import httpx

AUTH_URL = "http://localhost:8001"
REQ_URL = "http://localhost:8002"
NOTIF_URL = "http://localhost:8003"

st.set_page_config(page_title="Smart Service Request Portal", layout="wide")

# --- Session init ---
if "token" not in st.session_state:
    st.session_state.token = None

def auth_header():
    return {"Authorization": f"Bearer {st.session_state.token}"} if st.session_state.token else {}

st.title("Smart Service Request Portal")

# ---- Login ----
with st.sidebar:
    st.header("Login")
    u = st.text_input("Username", value="admin")
    p = st.text_input("Password", value="admin", type="password")

    if st.button("Login"):
        r = httpx.post(f"{AUTH_URL}/login", json={"username": u, "password": p})
        if r.status_code == 200:
            st.session_state.token = r.json()["access_token"]
            st.success("Logged in")
        else:
            st.error("Login failed")

    st.divider()
    st.write("Token set:", "✅" if st.session_state.token else "❌")

    # ✅ SHOW TOKEN HERE (COPY)
    if st.session_state.token:
        st.text_area(
            "JWT Token (copy this)",
            st.session_state.token,
            height=140
        )

if not st.session_state.token:
    st.info("Login first (admin/admin).")
    st.stop()

# ---- Create Request ----
st.subheader("Create a New Request")
with st.form("create_form"):
    c1, c2, c3 = st.columns(3)
    title = c1.text_input("Title")
    category = c2.selectbox("Category", ["IT", "Admin", "Facilities"])
    priority = c3.selectbox("Priority", ["Low", "Medium", "High"])
    description = st.text_area("Description")
    c4, c5 = st.columns(2)
    requester_name = c4.text_input("Requester Name")
    requester_email = c5.text_input("Requester Email")
    submitted = st.form_submit_button("Create Request")

if submitted:
    payload = {
        "title": title,
        "category": category,
        "description": description,
        "priority": priority,
        "requester_name": requester_name,
        "requester_email": requester_email,
    }
    r = httpx.post(f"{REQ_URL}/requests", json=payload, headers=auth_header())
    if r.status_code == 200:
        st.success(f"Created request #{r.json()['id']}")
    else:
        st.error(r.text)

st.divider()

# ---- Filters ----
st.subheader("Requests")
f1, f2, f3 = st.columns(3)
f_category = f1.selectbox("Filter Category", ["", "IT", "Admin", "Facilities"])
f_status = f2.selectbox("Filter Status", ["", "Open", "In Progress", "Resolved"])
f_priority = f3.selectbox("Filter Priority", ["", "Low", "Medium", "High"])

params = {}
if f_category: params["category"] = f_category
if f_status: params["status"] = f_status
if f_priority: params["priority"] = f_priority

r = httpx.get(f"{REQ_URL}/requests", params=params, headers=auth_header())
if r.status_code != 200:
    st.error(r.text)
    st.stop()

requests = r.json()

if not requests:
    st.warning("No requests found.")
else:
    for req in requests:
        with st.expander(f"#{req['id']} | {req['title']} | {req['priority']} | {req['status']}"):
            st.write("Category:", req["category"])
            st.write("Requester:", req["requester_name"], "|", req["requester_email"])
            st.write("Description:", req["description"])
            st.write("Created:", req["created_at"])

            new_status = st.selectbox(
                f"Update Status for #{req['id']}",
                ["Open", "In Progress", "Resolved"],
                index=["Open", "In Progress", "Resolved"].index(req["status"]),
                key=f"status_{req['id']}"
            )

            if st.button(f"Apply Status #{req['id']}", key=f"btn_{req['id']}"):
                rr = httpx.patch(
                    f"{REQ_URL}/requests/{req['id']}/status",
                    json={"status": new_status},
                    headers=auth_header()
                )
                if rr.status_code == 200:
                    st.success("Updated. Refresh page to see changes.")
                else:
                    st.error(rr.text)

st.divider()

# ---- Notifications ----
st.subheader("Notifications (Bonus)")
email_filter = st.text_input("Filter notifications by email (optional)")
nr = httpx.get(
    f"{NOTIF_URL}/notifications",
    params={"email": email_filter} if email_filter else None
)
if nr.status_code == 200:
    for n in nr.json()[:10]:
        st.write(f"📩 {n['email']} | Req #{n['request_id']} | {n['message']} | {n['created_at']}")
else:
    st.error(nr.text)
