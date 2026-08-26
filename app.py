import streamlit as st

from schemes import find_schemes
from eligibility import (
    check_eligibility,
    calculate_document_readiness
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CivicSahayak AI",
    page_icon="🇮🇳",
    layout="wide"
)


# =========================================================
# HEADER
# =========================================================

st.title("🇮🇳 CivicSahayak AI")

st.subheader(
    "Smart Government Scheme Discovery & Eligibility Assistant"
)

st.write(
    "Enter your details and CivicSahayak will help you discover "
    "potentially relevant government schemes, check how closely "
    "your profile matches their requirements, and show which "
    "documents you may still need."
)

st.divider()


# =========================================================
# USER PROFILE
# =========================================================

st.header("👤 Your Profile")

col1, col2 = st.columns(2)


with col1:

    name = st.text_input(
        "Your Name",
        placeholder="Enter your name"
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        value=20
    )

    education = st.selectbox(
        "Education Level",
        [
            "School",
            "College",
            "Graduate",
            "Postgraduate",
            "Any"
        ]
    )


with col2:

    state = st.selectbox(
        "State",
        [
            "Uttar Pradesh",
            "Delhi",
            "Maharashtra",
            "Rajasthan",
            "Madhya Pradesh",
            "Bihar",
            "Punjab",
            "Haryana",
            "Gujarat",
            "Other"
        ]
    )

    annual_income = st.number_input(
        "Annual Family Income (₹)",
        min_value=0,
        value=200000,
        step=10000
    )

    category = st.selectbox(
        "Type of Assistance",
        [
            "Education",
            "Agriculture",
            "Skill Development",
            "Entrepreneurship"
        ]
    )


st.divider()


# =========================================================
# DOCUMENTS AVAILABLE
# =========================================================

st.header("📄 Documents Available")

st.write(
    "Select the documents that you currently have."
)

doc_col1, doc_col2 = st.columns(2)


with doc_col1:

    has_aadhaar = st.checkbox(
        "Aadhaar Card"
    )

    has_income_certificate = st.checkbox(
        "Income Certificate"
    )

    has_marksheet = st.checkbox(
        "Marksheet / Academic Certificate"
    )


with doc_col2:

    has_bank_account = st.checkbox(
        "Bank Account / Passbook"
    )

    has_domicile = st.checkbox(
        "Domicile Certificate"
    )

    has_land_records = st.checkbox(
        "Land Records"
    )


# =========================================================
# CREATE USER DOCUMENT LIST
# =========================================================

user_documents = []


if has_aadhaar:

    user_documents.append(
        "Aadhaar Card"
    )


if has_income_certificate:

    user_documents.append(
        "Income Certificate"
    )


if has_marksheet:

    user_documents.extend(
        [
            "Marksheet",
            "Academic Certificate",
            "Education Certificate"
        ]
    )


if has_bank_account:

    user_documents.extend(
        [
            "Bank Account",
            "Bank Passbook",
            "Bank Details"
        ]
    )


if has_domicile:

    user_documents.append(
        "Domicile Certificate"
    )


if has_land_records:

    user_documents.append(
        "Land Records"
    )


st.divider()


# =========================================================
# SEARCH BUTTON
# =========================================================

if st.button(
    "🔍 Find & Check Schemes",
    use_container_width=True
):

    # -----------------------------------------------------
    # NAME VALIDATION
    # -----------------------------------------------------

    if name.strip() == "":

        st.warning(
            "Please enter your name before searching."
        )

    else:

        # -------------------------------------------------
        # FIND SCHEMES
        # -------------------------------------------------

        schemes = find_schemes(
            category
        )


        st.header(
            f"🎯 Scheme Recommendations for {name}"
        )


        # -------------------------------------------------
        # NO RESULTS
        # -------------------------------------------------

        if schemes.empty:

            st.warning(
                "No schemes are currently available "
                "for this category."
            )


        # -------------------------------------------------
        # RESULTS FOUND
        # -------------------------------------------------

        else:

            st.write(
                f"We found {len(schemes)} scheme(s) "
                "to analyse."
            )


            # =================================================
            # LOOP THROUGH SCHEMES
            # =================================================

            for index, scheme in schemes.iterrows():

                # ---------------------------------------------
                # CHECK PROFILE ELIGIBILITY
                # ---------------------------------------------

                (
                    score,
                    status,
                    matched_conditions,
                    failed_conditions

                ) = check_eligibility(

                    scheme,
                    age,
                    annual_income,
                    education,
                    state
                )


                # ---------------------------------------------
                # CALCULATE DOCUMENT READINESS
                # ---------------------------------------------

                (
                    readiness_score,
                    available_documents,
                    missing_documents

                ) = calculate_document_readiness(

                    scheme["documents"],
                    user_documents
                )


                # =================================================
                # SCHEME CARD
                # =================================================

                with st.container(border=True):

                    st.subheader(
                        f"🏛️ {scheme['scheme_name']}"
                    )


                    st.write(
                        scheme["description"]
                    )


                    # =============================================
                    # TOP METRICS
                    # =============================================

                    left, middle, right = st.columns(3)


                    with left:

                        st.metric(
                            "Profile Match",
                            f"{score}%"
                        )


                    with middle:

                        st.metric(
                            "Document Readiness",
                            f"{readiness_score}%"
                        )


                    with right:

                        st.write(
                            "**Availability**"
                        )

                        st.write(
                            scheme["state"]
                        )


                    # =============================================
                    # MATCH STATUS
                    # =============================================

                    st.write(
                        "### Match Status"
                    )


                    if status == "Highly Matching":

                        st.success(
                            f"✅ {status}"
                        )


                    elif status == "Possibly Eligible":

                        st.info(
                            f"ℹ️ {status}"
                        )


                    elif status == "Partial Match":

                        st.warning(
                            f"⚠️ {status}"
                        )


                    else:

                        st.error(
                            f"❌ {status}"
                        )


                    # =============================================
                    # PROFILE MATCH BAR
                    # =============================================

                    st.write(
                        "**Profile Match**"
                    )

                    st.progress(
                        score / 100
                    )


                    # =============================================
                    # ELIGIBILITY ANALYSIS
                    # =============================================

                    with st.expander(
                        "✅ View Eligibility Analysis"
                    ):

                        if matched_conditions:

                            st.write(
                                "### ✅ Requirements You Match"
                            )


                            for condition in matched_conditions:

                                st.success(
                                    f"✓ {condition}"
                                )


                        if failed_conditions:

                            st.write(
                                "### ⚠️ Requirements To Review"
                            )


                            for condition in failed_conditions:

                                st.warning(
                                    f"⚠ {condition}"
                                )


                        if not failed_conditions:

                            st.success(
                                "Your profile currently matches "
                                "all rules stored in our dataset."
                            )


                    # =============================================
                    # APPLICATION READINESS
                    # =============================================

                    with st.expander(
                        "📄 Application Readiness"
                    ):

                        st.write(
                            f"### Readiness Score: "
                            f"{readiness_score}%"
                        )


                        st.progress(
                            readiness_score / 100
                        )


                        # -----------------------------------------
                        # AVAILABLE DOCUMENTS
                        # -----------------------------------------

                        if available_documents:

                            st.write(
                                "### ✅ Documents Available"
                            )


                            for document in available_documents:

                                st.success(
                                    f"✓ {document}"
                                )


                        # -----------------------------------------
                        # MISSING DOCUMENTS
                        # -----------------------------------------

                        if missing_documents:

                            st.write(
                                "### ❌ Documents You May Still Need"
                            )


                            for document in missing_documents:

                                st.error(
                                    f"✗ {document}"
                                )


                        # -----------------------------------------
                        # READINESS MESSAGE
                        # -----------------------------------------

                        if readiness_score == 100:

                            st.success(
                                "🎉 Your required documents "
                                "appear ready."
                            )


                        elif readiness_score >= 60:

                            st.info(
                                "You are partly prepared. "
                                "Collect the remaining documents "
                                "before applying."
                            )


                        else:

                            st.warning(
                                "Several required documents "
                                "may still be missing."
                            )


                    # =============================================
                    # BASIC SCHEME INFORMATION
                    # =============================================

                    with st.expander(
                        "ℹ️ Scheme Details"
                    ):

                        st.write(
                            f"**Category:** "
                            f"{scheme['category']}"
                        )

                        st.write(
                            f"**Available In:** "
                            f"{scheme['state']}"
                        )

                        st.write(
                            f"**Minimum Age:** "
                            f"{scheme['min_age']}"
                        )

                        st.write(
                            f"**Maximum Age:** "
                            f"{scheme['max_age']}"
                        )


                        if scheme["max_income"] >= 9999999:

                            st.write(
                                "**Income Limit:** "
                                "No specific limit in current dataset"
                            )

                        else:

                            st.write(
                                f"**Maximum Annual Income:** "
                                f"₹{scheme['max_income']:,.0f}"
                            )


                        st.write(
                            f"**Education Requirement:** "
                            f"{scheme['education']}"
                        )


                    # =============================================
                    # OFFICIAL WEBSITE
                    # =============================================

                    st.link_button(
                        "🌐 Visit Official Website",
                        scheme["official_website"]
                    )


                    st.caption(
                        "⚠️ Always verify final eligibility, "
                        "documents, deadlines and application "
                        "requirements on the official government website."
                    )


# =========================================================
# FOOTER
# =========================================================

st.divider()


st.caption(
    "🇮🇳 CivicSahayak AI — Helping citizens understand "
    "government schemes more easily."
)


st.caption(
    "⚠️ This application currently provides informational "
    "guidance based on its stored dataset. Match scores are "
    "rule-based and do not represent an official government "
    "eligibility decision."
)