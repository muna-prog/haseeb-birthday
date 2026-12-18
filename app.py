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
    try:
        img2 = Image.open("haseeb2.jpg")
        st.image(img2, caption="Our Fav Moment ❤️🎂", width=300)
    except:
        st.write("📸 photo yahan ay gii")

    st.markdown("---")
    st.markdown("## 🎂")
    st.markdown("""
    **Haseeb Saeen,**
    🎂✨ *Happy Birthday*
     *Happy Birthday, My Love! 🎂❤️*

Every day with you is a blessing, and I'm sooo thankful to Allah for bringing you into my life. 🥹🤲

Calling you my partner fills my heart with pure joy. 💖
To be honest, I never imagined I'd meet someone as incredible as you. But here you are, becoming everything I ever wanted and more — a true peace of mind. 🫶✨

I don't even know where to begin because putting my feelings for you into words feels almost impossible. 🥺💭
You came into my life so quietly, but somehow you changed everything so deeply. ✨
With you, love doesn't feel complicated — it feels safe, warm, and real. 🏡❤️

You are the one I look for in every room, the one who makes ordinary days feel special just by being there. 👀💖
Your voice calms me, your smile fixes my worst moods, and your presence alone makes me feel protected in a way I can't explain. 🫂🥹

Words fail to capture just how special you are to me. You've become a part of me in a way I didn't think was possible, and I hope this connection only grows as time goes on. ⏳❤️

I like you sooo much, more than I've ever liked anyone before. Falling for you has been the BEST thing that ever happened to me, and I hope we continue to experience beautiful memories. 💍🤍🕊️

The day we first connected will always be OUR day — the day everything changed for the better. Meeting you has been the greatest blessing of my life. 💫

On your special day, I just want you to know how much you mean to me. Thank you for all the laughter, care, and beautiful memories we've shared.💐 😍
You make even the ordinary days feel sooo special.

I pray this year brings you happiness, success, good health, and everything you've been silently working for. 🤲✨
May your smile never fade and your dreams continue to come true. 😁💫

*You're not just my czn. You're my comfort, my peace, and my favourite person in the world. 🌍❤️*

*Happiest Birthday, My Sweetheart! 🥳💕*
*Stay with me forever, ok? Promise? 🤞*
From;
*- Your Muna * 🥂🎈💃
     To;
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
