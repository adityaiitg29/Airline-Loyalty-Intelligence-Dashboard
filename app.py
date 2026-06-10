import streamlit as st
import pandas as pd


st.set_page_config(
    page_title="Airline Loyalty Intelligence Dashboard",
    page_icon="✈️",
    layout="wide"
)


df = pd.read_csv("model_df.csv")


st.sidebar.title("✈️ Loyalty Navigator")

page = st.sidebar.radio(
    "Navigation",
    [
        "Executive Summary",
        "Customer Segments",
        "Visual Analytics",
        "Member Lookup",
        "Retention Actions"
    ]
)


if page == "Executive Summary":

    st.title("Airline Loyalty Intelligence Dashboard")

    st.markdown("""
    This platform helps identify customer segments,
    understand churn behavior, and recommend targeted
    retention strategies for airline loyalty programs.
    """)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Customers", len(df))
    c2.metric("Segments", df["Cluster"].nunique())
    c3.metric("Accuracy", "79.48%")
    c4.metric("ROC-AUC", "85.11%")

    st.divider()

    st.success("""
    Key Findings

    • Three distinct customer segments were identified.

    • Cluster 1 contains high-value loyal customers.

    • Cluster 0 contains low-activity customers at risk of churn.

    • Personalized interventions can improve retention and loyalty.
    """)


elif page == "Customer Segments":

    st.title("👥 Customer Segment Explorer")

    segment = st.selectbox(
        "Select Customer Segment",
        sorted(df["Cluster"].unique())
    )

    seg_df = df[df["Cluster"] == segment]

    if segment == 0:

        st.error("🚨 At-Risk Customers")

        description = """
        Customers with extremely low flight activity,
        weak engagement and high churn risk.
        """

    elif segment == 1:

        st.success("⭐ High Value Loyal Customers")

        description = """
        Premium customers with the highest
        flight activity and loyalty value.
        """

    else:

        st.info("✈️ Regular Travelers")

        description = """
        Active customers with moderate CLV
        and strong growth potential.
        """

    st.markdown(description)

    c1, c2, c3 = st.columns(3)

    c1.metric("Customers", len(seg_df))
    c2.metric("Avg Flights", round(seg_df["Total Flights"].mean(), 2))
    c3.metric("Avg CLV", round(seg_df["CLV"].mean(), 2))

    st.divider()

    st.subheader("Sample Customer Records")

    st.dataframe(seg_df.head(50))


elif page == "Visual Analytics":

    st.title("Visual Analytics")

    st.subheader("Customer Segment Distribution")
    st.image("cluster_distribution.png")

    st.info("""
    Three customer segments were identified using
    K-Means clustering.
    """)

    st.divider()

    st.subheader("Feature Importance")
    st.image("feature_importance.png")

    st.info("""
    Random Forest identified the most influential
    variables contributing to churn prediction.
    """)

    st.divider()

    st.subheader("Confusion Matrix")
    st.image("confusion_matrix.png")

    st.info("""
    Model classification performance on the
    churn prediction task.
    """)

    st.divider()

    st.subheader("Correlation Heatmap")
    st.image("correlation_heatmap.png")

    st.info("""
    Correlation analysis between behavioral,
    loyalty and customer value metrics.
    """)

    st.divider()

    st.subheader("K-Means Elbow Curve")
    st.image("elbow_curve.png")

    st.info("""
    The elbow method supported selecting
    three customer segments.
    """)


elif page == "Member Lookup":

    st.title("Member Lookup")

    loyalty_number = st.number_input(
        "Enter Loyalty Number",
        step=1
    )

    result = df[df["Loyalty Number"] == loyalty_number]

    if not result.empty:

        row = result.iloc[0]

        st.success("Customer Found")

        st.write("CLV:", round(row["CLV"], 2))
        st.write("Total Flights:", row["Total Flights"])
        st.write("Distance:", round(row["Distance"], 2))
        st.write("Cluster:", row["Cluster"])


elif page == "Retention Actions":

    st.title("Smart Retention Recommendations")

    segment = st.selectbox(
        "Select Customer Segment",
        sorted(df["Cluster"].unique())
    )

    if segment == 0:

        st.error("🚨 At-Risk Customers")

        st.markdown("""
        ### Recommended Actions

        **1. Win-Back Campaign**
        - Personalized comeback offers
        - Bonus miles incentives
        - Discount vouchers

        **2. Points Expiry Reminder**
        - Encourage redemption activity
        - Increase engagement

        **3. Customer Feedback Outreach**
        - Survey inactive customers
        - Identify churn drivers

        **Expected Impact**
        - Reduce churn risk
        - Improve reactivation rate
        """)

    elif segment == 1:

        st.success("⭐ High Value Loyal Customers")

        st.markdown("""
        ### Recommended Actions

        **1. Exclusive Tier Upgrades**
        - Accelerated status progression
        - VIP recognition

        **2. Personalized Travel Offers**
        - Tailored destination recommendations
        - Premium promotions

        **3. Priority Customer Support**
        - Dedicated support channel
        - Faster resolution

        **Expected Impact**
        - Improve retention
        - Increase customer lifetime value
        """)

    else:

        st.info("✈️ Regular Travelers")

        st.markdown("""
        ### Recommended Actions

        **1. Flight Milestone Rewards**
        - Reward repeat travel behavior

        **2. Travel Bundle Promotions**
        - Seasonal packages
        - Premium upsell opportunities

        **3. Tier Progress Notifications**
        - Encourage additional bookings

        **Expected Impact**
        - Increase engagement
        - Move customers to higher-value tiers
        """)

