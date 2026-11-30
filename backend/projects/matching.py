
def calculate_match_score(profile, requirement):
    """
    Calculate how well a developer matches a project requirement.

    Weights:
    Skills       = 60%
    Role         = 20%
    Availability = 10%
    Experience   = 10%

    Returns the overall match percentage and score breakdown.
    """

    # 1. Get required skills and developer skills
    required_skills = list(requirement.required_skills.all())
    developer_skills = list(profile.skills.all())

    required_skill_ids = {skill.id for skill in required_skills}
    developer_skill_ids = {skill.id for skill in developer_skills}

    # Find matched and missing skills
    matched_skills = required_skill_ids & developer_skill_ids
    missing_skills = required_skill_ids - developer_skill_ids

    # 2. Calculate skill match
    if required_skill_ids:
        skill_score = len(matched_skills) / len(required_skill_ids)
    else:
        # No required skills means no skill mismatch
        skill_score = 1.0

    # 3. Calculate role match
    role_match = profile.roles.filter(
        id=requirement.role_id
    ).exists()

    role_score = 1.0 if role_match else 0.0

    # 4. Calculate availability score
    availability_scores = {
        'OPEN': 1.0,
        'BUSY': 0.5,
        'UNAVAILABLE': 0.0,
    }

    availability_score = availability_scores.get(
        profile.availability,
        0.0
    )

    # 5. Calculate experience score
    experience_years = max(profile.years_of_experience, 0)

    experience_score = min(
        experience_years / 3,
        1.0
    )

    # 6. Calculate weighted overall score
    total_score = (
        0.6 * skill_score
        + 0.2 * role_score
        + 0.1 * availability_score
        + 0.1 * experience_score
    )

    # 7. Prepare skill names for the response
    matched_skill_names = [
        skill.name
        for skill in required_skills
        if skill.id in matched_skills
    ]

    missing_skill_names = [
        skill.name
        for skill in required_skills
        if skill.id in missing_skills
    ]

    return {
        'match_percentage': round(total_score * 100, 2),

        'skill_match': {
            'matched': matched_skill_names,
            'missing': missing_skill_names,
            'percentage': round(skill_score * 100, 2),
        },

        'role_match': role_match,

        'availability': {
            'status': profile.availability,
            'score': round(availability_score * 100, 2),
        },

        'experience': {
            'years': experience_years,
            'score': round(experience_score * 100, 2),
        },
    }
