import google.generativeai as genai
import json

# Configure API key
genai.configure(api_key="YOUR_GEMINI_API_KEY")

# Create model
model = genai.GenerativeModel("gemini-1.5-pro")

# Query
prompt = 'List 3 benefits of Python for data science. Respond in strict JSON format with a key "benefits".'

# Generate response
response = model.generate_content(prompt)

# Try parsing as JSON
try:
    result = json.loads(response.text)
except json.JSONDecodeError:
    print("Invalid JSON response. Wrapping output in JSON.")
    result = {"benefits": [response.text]}

print(result)

{
  "benefits": [
    "Extensive libraries like NumPy, pandas, scikit-learn",
    "Easy to learn and use for rapid prototyping",
    "Strong community support and resources"
  ]
}
