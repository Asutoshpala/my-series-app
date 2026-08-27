import streamlit as st

st.set_page_config(
    page_title="Number System Reasoning",
    page_icon="🔢",
    layout="centered"
)

st.title("🔢 Number System Reasoning / సంఖ్యా విధానం")
st.subheader(
    "Think • Solve • Check / ఆలోచించండి • పరిష్కరించండి • తనిఖీ చేయండి")

st.write(
    "Choose a topic and solve the question."
    " / ఒక అంశాన్ని ఎంచుకుని ప్రశ్నను పరిష్కరించండి."
)

st.divider()

# ------------------------------------------------
# TOPIC SELECTION
# ------------------------------------------------

topics = {
    "Even or Odd / సరి లేదా బేసి సంఖ్య": "Even or Odd",
    "Prime or Composite / ప్రధాన లేదా సంయుక్త సంఖ్య": "Prime or Composite",
    "Positive or Negative / ధనాత్మక లేదా ఋణాత్మక": "Positive or Negative",
    "Divisible by 5 / 5 తో భాగించబడుతుందా": "Divisible by 5",
    "Sum of Digits / అంకెల మొత్తం": "Sum of Digits",
    "Reverse of Number / సంఖ్యను తిప్పడం": "Reverse of Number",
    "Square of Number / సంఖ్య వర్గం": "Square of Number",
    "Cube of Number / సంఖ్య ఘనం": "Cube of Number"
}

selected_topic = st.selectbox(
    "Choose Reasoning Topic / రీజనింగ్ అంశాన్ని ఎంచుకోండి",
    list(topics.keys())
)

topic = topics[selected_topic]

number = st.number_input(
    "Enter a number / సంఖ్యను నమోదు చేయండి",
    min_value=-10000,
    max_value=10000,
    value=25,
    step=1
)

st.divider()

st.header("🧠 Your Question / మీ ప్రశ్న")

# ------------------------------------------------
# EVEN OR ODD
# ------------------------------------------------

if topic == "Even or Odd":

    st.write(
        f"**Is {number} Even or Odd?**  \n"
        f"**{number} సరి సంఖ్యా లేదా బేసి సంఖ్యా?**"
    )

    answer = st.selectbox(
        "Your Answer / మీ సమాధానం",
        ["Even / సరి", "Odd / బేసి"]
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        correct = "Even / సరి" if number % 2 == 0 else "Odd / బేసి"

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(f"❌ Wrong! / తప్పు! Correct answer: {correct}")


# ------------------------------------------------
# PRIME OR COMPOSITE
# ------------------------------------------------

elif topic == "Prime or Composite":

    st.write(
        f"**Is {number} Prime or Composite?**  \n"
        f"**{number} ప్రధాన సంఖ్యా లేదా సంయుక్త సంఖ్యా?**"
    )

    answer = st.selectbox(
        "Your Answer / మీ సమాధానం",
        [
            "Prime / ప్రధాన సంఖ్య",
            "Composite / సంయుక్త సంఖ్య",
            "Neither / రెండూ కాదు"
        ]
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        if number < 2:
            correct = "Neither / రెండూ కాదు"
        else:
            prime = True

            for i in range(2, int(number ** 0.5) + 1):
                if number % i == 0:
                    prime = False
                    break

            if prime:
                correct = "Prime / ప్రధాన సంఖ్య"
            else:
                correct = "Composite / సంయుక్త సంఖ్య"

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(f"❌ Wrong! / తప్పు! Correct answer: {correct}")


# ------------------------------------------------
# POSITIVE OR NEGATIVE
# ------------------------------------------------

elif topic == "Positive or Negative":

    st.write(
        f"**Is {number} Positive, Negative or Zero?**  \n"
        f"**{number} ధనాత్మకమా, ఋణాత్మకమా లేదా సున్నా?**"
    )

    answer = st.selectbox(
        "Your Answer / మీ సమాధానం",
        [
            "Positive / ధనాత్మక",
            "Negative / ఋణాత్మక",
            "Zero / సున్నా"
        ]
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        if number > 0:
            correct = "Positive / ధనాత్మక"
        elif number < 0:
            correct = "Negative / ఋణాత్మక"
        else:
            correct = "Zero / సున్నా"

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(f"❌ Wrong! / తప్పు! Correct answer: {correct}")


# ------------------------------------------------
# DIVISIBLE BY 5
# ------------------------------------------------

elif topic == "Divisible by 5":

    st.write(
        f"**Is {number} divisible by 5?**  \n"
        f"**{number} ను 5 తో భాగించవచ్చా?**"
    )

    answer = st.selectbox(
        "Your Answer / మీ సమాధానం",
        [
            "Yes / అవును",
            "No / కాదు"
        ]
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        correct = "Yes / అవును" if number % 5 == 0 else "No / కాదు"

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(f"❌ Wrong! / తప్పు! Correct answer: {correct}")


# ------------------------------------------------
# SUM OF DIGITS
# ------------------------------------------------

elif topic == "Sum of Digits":

    st.write(
        f"**Find the sum of digits of {number}**  \n"
        f"**{number} యొక్క అంకెల మొత్తాన్ని కనుగొనండి**"
    )

    answer = st.number_input(
        "Enter your answer / మీ సమాధానాన్ని నమోదు చేయండి",
        min_value=0,
        step=1
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        correct = sum(
            int(digit) for digit in str(abs(number))
        )

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(
                f"❌ Wrong! / తప్పు! Correct answer: {correct}"
            )


# ------------------------------------------------
# REVERSE NUMBER
# ------------------------------------------------

elif topic == "Reverse of Number":

    st.write(
        f"**Find the reverse of {number}**  \n"
        f"**{number} యొక్క తారుమారు సంఖ్యను కనుగొనండి**"
    )

    answer = st.number_input(
        "Enter your answer / మీ సమాధానాన్ని నమోదు చేయండి",
        step=1
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        correct = int(str(abs(number))[::-1])

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(
                f"❌ Wrong! / తప్పు! Correct answer: {correct}"
            )


# ------------------------------------------------
# SQUARE
# ------------------------------------------------

elif topic == "Square of Number":

    st.write(
        f"**What is the square of {number}?**  \n"
        f"**{number} యొక్క వర్గం ఎంత?**"
    )

    answer = st.number_input(
        "Enter your answer / మీ సమాధానాన్ని నమోదు చేయండి",
        step=1
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        correct = number ** 2

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(
                f"❌ Wrong! / తప్పు! Correct answer: {correct}"
            )


# ------------------------------------------------
# CUBE
# ------------------------------------------------

elif topic == "Cube of Number":

    st.write(
        f"**What is the cube of {number}?**  \n"
        f"**{number} యొక్క ఘనం ఎంత?**"
    )

    answer = st.number_input(
        "Enter your answer / మీ సమాధానాన్ని నమోదు చేయండి",
        step=1
    )

    if st.button("Check Answer / సమాధానాన్ని తనిఖీ చేయండి"):

        correct = number ** 3

        if answer == correct:
            st.success("🎉 Correct! / సరైన సమాధానం!")
        else:
            st.error(
                f"❌ Wrong! / తప్పు! Correct answer: {correct}"
            )


st.divider()

st.info(
    "💡 Practice different numbers and topics to improve your reasoning! "
    "/ మీ రీజనింగ్ నైపుణ్యాలను మెరుగుపరచడానికి వివిధ సంఖ్యలు మరియు అంశాలను సాధన చేయండి!"
)

st.caption(
    "🎓 Beginner Python • Number System Reasoning / "
    "ప్రారంభ Python • సంఖ్యా విధానం"
)
