from pyscript import when, display, document
import random


def normalize_whitespace(s: str) -> str:
    return " ".join(s.split())


@when("click", "#submit-btn")
def show_message(event):
    
    raw_name = document.querySelector("#name").value or ""
    raw_age = document.querySelector("#age").value or ""
    raw_school = document.querySelector("#school").value or ""

    # Clear output
    document.querySelector("#output").innerText = ""

    # Normalize
    name = normalize_whitespace(raw_name).strip()
    age_str = raw_age.strip()
    school = normalize_whitespace(raw_school).strip()

    
    if not name:
        display("Please enter your name.", target="output")
        return

    if not age_str.isdigit():
        display("Please enter a valid age (numbers only).", target="output")
        return

    age = int(age_str)

    
    descriptions = [
        "Loves math.",
        "loves sports.",
        "loves arts.",
        "loves technology.",
        "loves you.",
    ]

    short_desc = random.choice(descriptions)

    
    message = f"Name: {name}\nAge: {age}\nSchool: {school or 'N/A'}\n\n{short_desc}"

    display(message, target="output")


