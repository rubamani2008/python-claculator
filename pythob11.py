import pandas as pd
from google.colab import files

# Upload CSV file
uploaded = files.upload()

# Read dataset
df = pd.read_csv("experiment_11_prompting_techniques.csv")

positive_words = {
    "quick",
    "perfectly",
    "excellent",
    "helpful",
    "love",
    "early",
    "great",
}
negative_words = {
    "poor",
    "dull",
    "stopped",
    "broken",
    "slow",
    "unavailable",
}


def sentiment_demo(sentence):
  words = set(
      str(sentence).lower().replace(".", "").replace(",", "").split()
  )
  score = len(words & positive_words) - len(words & negative_words)
  return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"


def construct_prompt(row):
  role = row["Role"]
  task = row["Task"]
  text = row["Input_Text"]
  technique = row["Technique"]

  if technique == "Zero-Shot":
    return f"You are a {role}. {task}: {text}"
  elif technique == "One-Shot":
    return (
        f"You are a {role}. {task}. Example: "
        f"{row['Example_Input']} -> {row['Example_Output']}. New input: {text}"
    )
  elif technique == "Few-Shot":
    return (
        f"You are a {role}. {task}. Examples: "
        "Excellent service -> Positive; Poor quality -> Negative. "
        f"New input: {text}"
    )
  return f"Act as a {role}. {task}: {text}"


print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")
for _, row in df.iterrows():
  prompt = construct_prompt(row)
  task_lower = str(row["Task"]).lower()
  input_lower = str(row["Input_Text"]).lower()

  if "sentiment" in task_lower:
    response = sentiment_demo(row["Input_Text"])
  elif "priority" in task_lower:
    response = "High" if "unavailable" in input_lower else "Low"
  else:
    response = (
        "Suggested rewrite: Please share the project file at your earliest"
        " convenience."
    )

  print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")
  print("Constructed prompt:", prompt)
  print("Python demonstration response:", response)

print(
    "\nDemonstration completed. Responses use predefined Python rules, not a"
    " live LLM."
)
