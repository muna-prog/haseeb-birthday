import streamlit as st
from PIL import Image

st.set_page_config(page_title="For Haseeb Saeen ❤️", page_icon="🎂")

st.markdown("""
<style>
.stApp { background-color: #fff0f5; text-align: center; }
h1 { color: #d81b60 !important; text-align: center; }
p { text-align: center; font-size: 18px; color: #444; }
.stButton > button { background-color: #ff2e63; color: white; border-radius: 50px; padding: 12px 28px; font-size: 18px; font-weight: bold; border: none; width: 100%; }
</style>
""", unsafe_allow_html=True)

# Pehle page ko chupana hai
if "opened" not in st.session_state:
    st.session_state.opened = False

# STEP 1 - SIRF CAKE WALA PAGE
if not st.session_state.opened:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### 🎈 🎈 🎈")
    st.markdown("# Happy Birthday 🎂")
    st.markdown("## Haseeb Saeen ❤️")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("# 🎂")
    st.markdown("### 🕯️🕯️🕯️")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Mithuu ❣️ surprise for you...**")
    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("👇 Tap To Open 👇"):
        st.session_state.opened = True
        st.rerun()

    st.markdown("<br><br>")
    st.markdown("From Your Muna 💌")

# STEP 2 - OPEN HONE KE BAAD SAB KUCH
else:
    st.markdown("### 🎉 ✨ 💖 ✨ 🎉")
    st.title("Happy Birthday\nHaseeb Saeen ❤️")
    st.markdown("**My Favourite Person, My Everything**")
    st.markdown("### ✨ 22 January ✨")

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
    ✨ *Happy Birthday to my forever love!* 💖
You're the person I turn to for laughter, comfort, and advice, and I don't know what I'd do without you. 😂🤗💭
Every memory we've shared and every crazy adventure we've had together means the world to me. 🌍💫🤪
You are one of the most amazing people I know, and I feel blessed to call you my better half. 🥹🫶✨
May this birthday be as incredible as you are, filled with everything your heart desires. 🎉🎁💗
Cheers to many more years of love and fun! 🥂🎈💃

♡ Gözümün Nuru ♡ 🌸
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
