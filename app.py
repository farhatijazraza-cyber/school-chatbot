import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Arqam School Chatbot", page_icon="🎓")

# ---------------- HEADER ----------------
st.image("logo.png", width=100)
st.title("🎓 The Arqam Schools Hujra Shah Muqeem")
st.write("👋 Welcome! Ask about admissions, fee, timings, and more.")

# ---------------- RESPONSE FUNCTION ----------------
def get_response(user_input):
    user_input = user_input.lower()

    responses = {
        "fee": "💰 Fee: 3000 PKR per month\n\n📘 فیس: 3000 روپے ماہانہ",
        "timing": "⏰ Timing: 8 AM to 1 PM\n\n⏰ اوقات: صبح 8 بجے سے دوپہر 1 بجے تک",
        "admission": "✅ Admissions open\n📄 Required: B-Form, Pictures\n\nType 'admission form' to apply",
        "classes": "📚 Playgroup to Matric\n📖 Hifz & Nazra Available",
        "facilities": "🏫 Qualified Teachers\n💻 Computer Lab\n🕌 Islamic Environment",
        "contact": "📞 0301-7373573\n📱 WhatsApp Available below 👇",
        "location": "📍 Hujra Shah Muqeem",
        "transport": "🚌 Transport available (limited)",
        "uniform": "👕 White Shirt + Grey Pant",
        "rules": "📏 Discipline & regular attendance required",
        "events": "🎉 Annual Function, Exams, Islamic Programs",
        "images": "📸 Here are some glimpses of our school 👇"
    }

    for key in responses:
        if key in user_input:
            return responses[key]

    return "📞 Please contact school office for details\n\n📞 مزید معلومات کے لیے آفس سے رابطہ کریں"

# ---------------- SESSION ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome message
if not st.session_state.messages:
    st.session_state.messages.append({
        "role": "assistant",
        "content": "👋 Welcome! How can I help you today?"
    })

# ---------------- BUTTONS ----------------
st.subheader("Quick Options 👇")

buttons = [
    ("💰 Fee", "fee"),
    ("📘 Admission", "admission"),
    ("📝 Apply", "admission form"),
    ("⏰ Timing", "timing"),
    ("📚 Classes", "classes"),
    ("🏫 Facilities", "facilities"),
    ("📞 Contact", "contact"),
    ("📸 Gallery", "images"),
]

cols = st.columns(4)

user_input = None

for i, (label, value) in enumerate(buttons):
    if cols[i % 4].button(label):
        user_input = value

# ---------------- CHAT INPUT ----------------
chat_input = st.chat_input("Type your question...")

if chat_input:
    user_input = chat_input

# ---------------- CHAT LOGIC ----------------
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    reply = get_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": reply})

# ---------------- DISPLAY CHAT ----------------
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# ---------------- ADMISSION FORM ----------------
if user_input and "admission form" in user_input.lower():
    st.subheader("📝 Admission Form")

    name = st.text_input("Student Name")
    father = st.text_input("Father Name")
    phone = st.text_input("Phone Number")
    class_apply = st.selectbox("Class", ["Playgroup", "Nursery", "Prep", "1-10"])

    if st.button("Submit Form"):
        st.success("✅ Form Submitted Successfully!")
        st.write("📞 Our team will contact you soon.")

# ---------------- WHATSAPP BUTTON ----------------
st.markdown("### 📱 Contact on WhatsApp")
st.markdown("[👉 Click to Chat on WhatsApp](https://wa.me/923137373573)")

# ---------------- SCHOOL IMAGES ----------------
if user_input and "images" in user_input.lower():
    st.subheader("📸 School Gallery")
    st.image("logo.png")
    st.image("school2.jpg.png")
    st.image("school3.jpg")

# ---------------- FOOTER ----------------
st.markdown("---")
st.write("© Arqam School Hujra Shah Muqeem")