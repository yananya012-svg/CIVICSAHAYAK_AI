def check_eligibility(scheme, age, income, education, state):
    """
    Check whether a user's profile matches a government scheme.

    Returns:
        score: percentage match
        status: eligibility message
        matched_conditions: conditions satisfied
        failed_conditions: conditions not satisfied
    """

    total_conditions = 4
    matched = 0

    matched_conditions = []
    failed_conditions = []

    # -------------------------
    # AGE CHECK
    # -------------------------

    if scheme["min_age"] <= age <= scheme["max_age"]:
        matched += 1

        matched_conditions.append(
            f"Age requirement matched ({scheme['min_age']}-{scheme['max_age']} years)"
        )

    else:

        failed_conditions.append(
            f"Age should be between {scheme['min_age']} and {scheme['max_age']} years"
        )


    # -------------------------
    # INCOME CHECK
    # -------------------------

    if scheme["max_income"] >= 9999999:

        matched += 1

        matched_conditions.append(
            "No specific income limit in current dataset"
        )

    elif income <= scheme["max_income"]:

        matched += 1

        matched_conditions.append(
            f"Income is within ₹{scheme['max_income']:,.0f} limit"
        )

    else:

        failed_conditions.append(
            f"Annual family income should be ₹{scheme['max_income']:,.0f} or below"
        )


    # -------------------------
    # EDUCATION CHECK
    # -------------------------

    if scheme["education"] == "Any":

        matched += 1

        matched_conditions.append(
            "No specific education restriction"
        )

    elif education == scheme["education"]:

        matched += 1

        matched_conditions.append(
            f"Education requirement matched: {scheme['education']}"
        )

    else:

        failed_conditions.append(
            f"Required education level: {scheme['education']}"
        )


    # -------------------------
    # STATE CHECK
    # -------------------------

    if scheme["state"] == "All India" or scheme["state"] == state:

        matched += 1

        matched_conditions.append(
            f"Scheme is available in {state}"
        )

    else:

        failed_conditions.append(
            f"Scheme is available only in {scheme['state']}"
        )


    # -------------------------
    # MATCH SCORE
    # -------------------------

    score = int(
        (matched / total_conditions) * 100
    )


    # -------------------------
    # STATUS
    # -------------------------

    if score == 100:

        status = "Highly Matching"

    elif score >= 75:

        status = "Possibly Eligible"

    elif score >= 50:

        status = "Partial Match"

    else:

        status = "Low Match"


    return (
        score,
        status,
        matched_conditions,
        failed_conditions
    )
def calculate_document_readiness(required_documents, user_documents):
    """
    Calculate how prepared the user is based
    on required documents.
    """

    required_documents = [
        doc.strip()
        for doc in required_documents.split(";")
    ]


    if len(required_documents) == 0:

        return 100, [], []


    available = []

    missing = []


    for document in required_documents:

        if document in user_documents:

            available.append(
                document
            )

        else:

            missing.append(
                document
            )


    readiness_score = int(
        (
            len(available)
            /
            len(required_documents)
        )
        * 100
    )


    return (
        readiness_score,
        available,
        missing
    )