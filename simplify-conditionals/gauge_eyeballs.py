# By Kami Bigdely
# Introduce explaining variable (alias extract variable)
# Reference: https://www.researchgate.net/publication/305768969_The_role_of_eye_characteristics_in_facial_beauty_likability_and_attractiveness
import math

# Background: You are a computer engineer trying to sift through many profiles to find your soulmate. Unfortunately, there are too many profiles and it's getting tedious. You write a python script to scrape profiles info (such as height, age, etc) and images (for image processing) to figure out automatically who is attractive to you.

# Here is a part of the script:
# assuming you have extracted the following info from the profile's image.

eye_size = 0.47    # [cm^2]
eye_width = 24.2   # [mm]
eye_height = 23.7  # [mm]

iris_width = 20.2  # [mm]
iris_height = 19.7 # [mm]

iris_area = math.pi * (iris_width / 2) * (iris_height / 2)

iris_to_eye_area_ratio = iris_area / eye_size
eye_height_to_width_ratio = eye_height / eye_width

has_sufficient_eye_size = eye_size > 0.45
has_sufficient_iris_ratio = iris_to_eye_area_ratio >= 0.69
has_sufficient_eye_proportion = eye_height_to_width_ratio >= 0.59

if (
    has_sufficient_eye_size
    and has_sufficient_iris_ratio
    and has_sufficient_eye_proportion
):
    print(
        "I’m sorry I wasn’t part of your past, "
        "can I make it up by being in your future?"
    )