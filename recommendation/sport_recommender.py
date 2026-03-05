"""Rule-based fallback recommender for sports and equipment."""

from typing import List


def recommend_sports(age: int, height_cm: int, fitness_level: str, interests: List[str]) -> List[str]:
    sports = set(interests)

    if fitness_level == "beginner":
      sports.update(["Badminton", "Swimming"])
    elif fitness_level == "intermediate":
      sports.update(["Athletics", "Basketball"])
    else:
      sports.update(["Football", "Athletics"])

    if age < 14:
      sports.add("Table Tennis")
    if height_cm > 180:
      sports.add("Basketball")

    return list(sports)[:5]


def recommend_equipment(sport: str, level: str, position: str) -> List[str]:
    key = f"{sport.lower()}:{level.lower()}:{position.lower()}"
    rules = {
        "badminton:beginner:any": ["Beginner racket", "Shuttlecock pack", "Grip tape"],
        "football:beginner:goalkeeper": ["Goalkeeper gloves", "Training cones", "Ankle guards"],
    }
    return rules.get(key, [f"Standard {sport} kit", "Water bottle", "Training shoes"])
