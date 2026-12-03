import pandas as pd
from google.colab import files
from pathlib import Path
uploaded = files.upload()
df = pd.read_csv(&quot;experiment_12_technical_generation.csv&quot;)
templates = {
&quot;CSV Data Analysis&quot;: &#39;&#39;&#39;import pandas as pd
def column_average(filename, column):
data = pd.read_csv(filename)
if column not in data.columns:
raise ValueError(&quot;Column not found&quot;)
values = pd.to_numeric(data[column], errors=&quot;coerce&quot;).dropna()
if values.empty:
raise ValueError(&quot;No numeric values available&quot;)
return round(values.mean(), 2)
&#39;&#39;&#39;,
&quot;Temperature Conversion&quot;: &#39;&#39;&#39;def celsius_to_fahrenheit(celsius):
if not isinstance(celsius, (int, float)):
raise TypeError(&quot;Temperature must be numeric&quot;)
return round((celsius * 9 / 5) + 32, 2)
&quot;Password Validation&quot;: &#39;&#39;&#39;def check_password(password):
checks = {
&quot;Minimum 8 characters&quot;: len(password) &gt;= 8,
&quot;Uppercase&quot;: any(c.isupper() for c in password),
&quot;Lowercase&quot;: any(c.islower() for c in password),
&quot;Digit&quot;: any(c.isdigit() for c in password),
&quot;Special character&quot;: any(not c.isalnum() for c in password)
}
for rule, passed in checks.items():
print(rule, &quot;:&quot;, &quot;Pass&quot; if passed else &quot;Fail&quot;)
return all(checks.values())
&#39;&#39;&#39;,
&quot;List Statistics&quot;: &#39;&#39;&#39;def list_statistics(values):
if not values:
raise ValueError(&quot;List cannot be empty&quot;)
return {&quot;minimum&quot;: min(values), &quot;maximum&quot;: max(values),
&quot;range&quot;: max(values) - min(values)}
&#39;&#39;&#39;,
&quot;Text Analysis&quot;: &#39;&#39;&#39;import string
def analyze_text(text):
cleaned = text.translate(str.maketrans(&quot;&quot;, &quot;&quot;, string.punctuation)).lower()
words = cleaned.split()
return {&quot;total_words&quot;: len(words), &quot;unique_words&quot;: len(set(words))}
&#39;&#39;&#39;
}
output_dir = Path(&quot;generated_technical_content&quot;)
output_dir.mkdir(exist_ok=True)
print(&quot;----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----&quot;)
for _, row in df.iterrows():
topic = row[&quot;Topic&quot;]
code = templates[topic]
explanation = (
f&quot;Topic: {topic}\nAudience: {row[&#39;Audience&#39;]}\n&quot;
f&quot;Task: {row[&#39;Task_Description&#39;]}\n&quot;
f&quot;Requirements: {row[&#39;Requirements&#39;]}\n&quot;
&quot;Approach: validate inputs, process data and present a clear result.&quot;
)
file_stem = row[&quot;Task_ID&quot;].lower()
(output_dir / f&quot;{file_stem}.py&quot;).write_text(code, encoding=&quot;utf-8&quot;)
(output_dir / f&quot;{file_stem}_notes.txt&quot;).write_text(explanation, encoding=&quot;utf-8&quot;)
print(f&quot;\nTask ID: {row[&#39;Task_ID&#39;]} | Topic: {topic}&quot;)
print(explanation)
print(&quot;Saved:&quot;, f&quot;{file_stem}.py&quot;, &quot;and&quot;, f&quot;{file_stem}_notes.txt&quot;)
print(&quot;\nTotal generated files:&quot;, len(list(output_dir.iterdir())))
print(&quot;Template-based generation completed. No external LLM is called.&quot;)
