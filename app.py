
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Clinic No-Show Analyzer",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Clinic Appointment No-Show Analyzer")
st.write("Analyze appointment patterns and generate AI-powered reminders.")

REQUIRED_COLUMNS = [
    "appointment_id",
    "department",
    "weekday",
    "time_slot",
    "days_booked_ahead",
    "sms_sent",
    "no_show"
]

# Upload CSV
uploaded_file = st.file_uploader("Upload appointments CSV", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("The uploaded CSV is empty.")
            st.stop()

        missing_columns = [
            col for col in REQUIRED_COLUMNS if col not in df.columns
        ]

        if missing_columns:
            st.error(f"Missing required columns: {missing_columns}")
            st.stop()

        st.success("CSV uploaded successfully!")

        # Validate basic data
        if df[REQUIRED_COLUMNS].isnull().any().any():
            st.error("CSV contains missing values in required columns.")
            st.stop()

        if not df["no_show"].isin(["Yes", "No"]).all():
            st.error("no_show must contain only Yes or No.")
            st.stop()

        if not df["sms_sent"].isin(["Yes", "No"]).all():
            st.error("sms_sent must contain only Yes or No.")
            st.stop()

        st.subheader("Appointment Data Preview")
        st.dataframe(df.head(10), width="stretch")

        # Pandas analysis
        df["no_show_flag"] = df["no_show"].map({"Yes": 1, "No": 0})

        overall_rate = df["no_show_flag"].mean() * 100

        weekday_analysis = (
            df.groupby("weekday")["no_show_flag"].mean() * 100
        ).round(2)

        slot_analysis = (
            df.groupby("time_slot")["no_show_flag"].mean() * 100
        ).round(2)

        sms_analysis = (
            df.groupby("sms_sent")["no_show_flag"].mean() * 100
        ).round(2)

        df["booking_category"] = pd.cut(
            df["days_booked_ahead"],
            bins=[-1, 7, 14, 30],
            labels=["0-7 days", "8-14 days", "15-30 days"]
        )

        booking_analysis = (
            df.groupby("booking_category", observed=False)["no_show_flag"].mean() * 100
        ).round(2)

        st.subheader("No-Show Analysis")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Appointments", len(df))
        col2.metric("Total No-Shows", int(df["no_show_flag"].sum()))
        col3.metric("Overall No-Show Rate", f"{overall_rate:.2f}%")

        st.write("### No-Show Rate by Weekday")
        st.dataframe(weekday_analysis.rename("No-Show Rate (%)"))

        st.write("### No-Show Rate by Time Slot")
        st.dataframe(slot_analysis.rename("No-Show Rate (%)"))

        st.write("### No-Show Rate by Booking Lead Time")
        st.dataframe(booking_analysis.rename("No-Show Rate (%)"))

        st.write("### No-Show Rate by SMS Status")
        st.dataframe(sms_analysis.rename("No-Show Rate (%)"))

        # Weekday and time-slot heatmap
        st.subheader("Weekday vs Time Slot Heatmap")

        heatmap_data = (
            df.pivot_table(
                index="weekday",
                columns="time_slot",
                values="no_show_flag",
                aggfunc="mean"
            ) * 100
        )

        fig, ax = plt.subplots(figsize=(9, 5))
        sns.heatmap(
            heatmap_data,
            annot=True,
            fmt=".1f",
            cmap="Reds",
            ax=ax,
            cbar_kws={"label": "No-Show Rate (%)"}
        )

        ax.set_title("No-Show Rate by Weekday and Time Slot")
        ax.set_xlabel("Time Slot")
        ax.set_ylabel("Weekday")

        st.pyplot(fig)
        plt.close(fig)

        # AI analysis
        st.subheader("🤖 AI Insights and SMS Reminders")

        if not API_KEY:
            st.error("Groq API key not found. Check your .env file.")
            st.stop()

        if st.button("Generate AI Insights"):
            with st.spinner("Generating AI insights..."):

                try:
                    client = Groq(api_key=API_KEY)

                    analysis_data = {
                        "overall_no_show_rate": round(overall_rate, 2),
                        "weekday_rates": weekday_analysis.to_dict(),
                        "time_slot_rates": slot_analysis.to_dict(),
                        "booking_lead_time_rates": {
                            str(k): v for k, v in booking_analysis.to_dict().items()
                        },
                        "sms_status_rates": sms_analysis.to_dict(),
                        "weekday_slot_heatmap": heatmap_data.round(2).to_dict()
                    }

                    prompt = f"""
                    You are analyzing aggregated clinic appointment statistics.

                    Use ONLY the supplied statistics.

                    Statistics:
                    {analysis_data}

                    Provide:
                    1. A short summary of the main no-show patterns.
                    2. Exactly 3 appointment reminder SMS messages.
                    3. Operational suggestions based on the statistics.

                    SMS rules:
                    - Each message must be under 160 characters.
                    - Do not mention patient health conditions.
                    - Do not include personal or patient information.
                    - Use generic placeholders such as [Clinic Name].
                    - Show the character count for each SMS.

                    Do not provide medical advice.
                    """

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": "You are a clinic appointment data analyst. Do not provide medical advice."
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=0.3
                    )

                    ai_result = response.choices[0].message.content

                    if not ai_result:
                        st.warning("The AI returned an empty response.")
                    else:
                        st.markdown(ai_result)

                except Exception as e:
                    st.error(f"Groq API error: {e}")

    except pd.errors.EmptyDataError:
        st.error("The uploaded CSV has no data.")

    except Exception as e:
        st.error(f"Unable to process CSV: {e}")

else:
    st.info("Please upload your appointments.csv file to begin.")
