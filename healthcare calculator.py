
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="BMI Health Calculator",
    page_icon="⚕️",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0f7fa, #f3e5f5);
}
.main-title {
    text-align: center;
    color: #174a7e;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #555;
    font-size: 17px;
}
.result-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0px 4px 15px #00000015;
}
</style>
""", unsafe_allow_html=True)

# Application heading
st.markdown(
    '<div class="main-title">⚕️ BMI Health Calculator</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Calculate your Body Mass Index easily</div>',
    unsafe_allow_html=True
)

st.write("")

# Input section
st.subheader("Enter Your Details")

weight = st.number_input(
    "⚖️ Weight (in kg)",
    min_value=1.0,
    max_value=500.0,
    value=65.0,
    step=0.5
)

height = st.number_input(
    "📏 Height (in cm)",
    min_value=50.0,
    max_value=250.0,
    value=170.0,
    step=1.0
)

# Calculate button
if st.button("Calculate My BMI", use_container_width=True):

    height_m = height / 100
    bmi = weight / (height_m ** 2)

    # BMI classification for adults
    if bmi < 18.5:
        category = "Underweight"
        color = "#2196F3"
        advice = "Your BMI is below the usual healthy adult range."
    elif bmi < 25:
        category = "Normal Weight"
        color = "#2E9D50"
        advice = "Your BMI is within the usual healthy adult range."
    elif bmi < 30:
        category = "Overweight"
        color = "#FF9800"
        advice = "Your BMI is above the usual healthy adult range."
    else:
        category = "Obesity"
        color = "#E53935"
        advice = "Your BMI is in the obesity range."

    # Display results
    st.markdown("---")
    st.subheader("Your BMI Result")

    st.markdown(
        f"""
        <div class="result-card">
            <h3 style="color:#555;">Your BMI is</h3>
            <h1 style="color:{color}; font-size:55px;">
                {bmi:.2f}
            </h1>
            <h2 style="color:{color};">{category}</h2>
            <p style="color:#555;">{advice}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.progress(min(bmi / 40, 1.0))

    st.caption(
        "BMI is a screening measure, not a diagnosis. "
        "Adult BMI categories are not intended for children."
    )

    st.subheader("BMI Reference Chart")

    st.table({
        "BMI Range": [
            "Below 18.5",
            "18.5 – 24.9",
            "25 – 29.9",
            "30 and above"
        ],
        "Category": [
            "Underweight",
            "Normal Weight",
            "Overweight",
            "Obesity"
        ]
    })

# Footer
st.markdown("---")
st.caption("Developed using Python and Streamlit | BMI Health Calculator")
