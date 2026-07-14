def calculate_match_score(candidate_skills, required_skills):
    """
    Compare candidate skills with job required skills
    and calculate percentage match.
    """

    # Convert skills into lowercase sets
    candidate_set = set(
        skill.strip().lower()
        for skill in candidate_skills.split(',')
    )

    required_set = set(
        skill.strip().lower()
        for skill in required_skills.split(',')
    )


    # Find matched and missing skills

    matched_skills = candidate_set.intersection(
        required_set
    )

    missing_skills = required_set.difference(
        candidate_set
    )


    # Calculate percentage

    if len(required_set) == 0:
        score = 0

    else:
        score = (
            len(matched_skills)
            /
            len(required_set)
        ) * 100


    return {

        "score": round(score, 2),

        "matched_skills": list(
            matched_skills
        ),

        "missing_skills": list(
            missing_skills
        )

    }