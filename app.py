import streamlit as st
from PIL import Image

# Page Setting
st.set_page_config(page_title="Happy Birthday Haseeb Saeen ❤️", page_icon="🎂")

# Pink Background
st.markdown("""
<style>
.stApp { background-color: #fff0f5; text-align: center; }
h1 { color: #d81b60 !important; text-align: center; }
p { text-align: center; font-size: 18px; color: #444; }
.stButton > button { background-color: #ff2e63; color: white; border-radius: 50px; padding: 12px 28px; font-size: 17px; font-weight: bold; border: none; }
</style>
""", unsafe_allow_html=True)

st.markdown("### 🎈 🎂 🎈")
st.title("Happy Birthday\nHaseeb Saeen ❤️")
st.markdown("**My Favourite Person, My Everything**")
st.markdown("### ✨ 22 January ✨")

# Photo - yahan photo ka naam haseeb.jpg hona chahiye
try:
    img = Image.open("haseeb.jpg")
    st.image(img, width=300)
except:
    st.write("📸 Photo yahan aayegi")

st.markdown("---")

st.markdown("## 🎂")
st.markdown("""
**Haseeb Saeen,**
🎂✨ *Happy Birthday* to my best partner, weirdo equal, other half, crazy love and the most beautiful idiot on earth! 🫣💖
To explain in words how much you mean to me would be an impossibility. 🥺💭
I would give up eating chocolates before doing that 🍫🙈
The time I've spent holding your hands were the best time of my entire life 🤝💗
Happy Birthday 🎉🎂
Just imagine me doing that now...
Hug ur phn, close to your chest and hear me screaming into your ear 📱🫂
Happy Birthday hasii🥳💕
You've taught me to see beauty where there wasn't any... ✨👀
You've taught me that it isn't weird to be the craziest one 🤪
All the memories we made together are not just memories. They are poems etched in my heart... 📝❤️
Poems only we both can understand. 🫀🔐
**Please stay with me forever, never leave me alone.**
""")

if st.button("🎁 Tap Here - Surprise Hai"):
    st.balloons()
    st.success("I Choose You, Today, Tomorrow, Forever! ❤️")
    st.write("From Your Muna 💌 - 22 January Forever!")

st.markdown("---")
st.markdown("### 🎈 Make A Wish 🎈")
st.markdown("close your eyes and make a wish!")
st.markdown("## 🎂 🕯️🕯️🕯️")
st.markdown("Made with all my love - Muna ❤️")
st.markdown("22 January Forever!")