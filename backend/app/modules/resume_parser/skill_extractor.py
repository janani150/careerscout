
# skill_extractor.py

import re

from .skill_dictionary import SKILL_DICTIONARY


def extract_skills(text):

    if not text:
        return []

    text = text.lower()

    found_skills = set()

    for category, skills in SKILL_DICTIONARY.items():

        for canonical_skill, aliases in skills.items():

            # Check canonical skill and its alternative names
            terms = [canonical_skill] + aliases

            for term in terms:

                # Match complete terms, not partial words
                pattern = (
                    r"(?<![a-z0-9])"
                    + re.escape(term.lower())
                    + r"(?![a-z0-9])"
                )

                if re.search(pattern, text):

                    found_skills.add(canonical_skill)

                    break

    return sorted(found_skills, key=str.lower)


def extract_skills_by_category(text):

    if not text:
        return {}

    text = text.lower()

    extracted = {}

    for category, skills in SKILL_DICTIONARY.items():

        category_skills = []

        for canonical_skill, aliases in skills.items():

            terms = [canonical_skill] + aliases

            for term in terms:

                pattern = (
                    r"(?<![a-z0-9])"
                    + re.escape(term.lower())
                    + r"(?![a-z0-9])"
                )

                if re.search(pattern, text):

                    category_skills.append(canonical_skill)

                    break

        if category_skills:

            extracted[category] = sorted(
                set(category_skills),
                key=str.lower
            )

    return extracted
