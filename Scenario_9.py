import json
import os

import google.generativeai as genai


def get_json_response(prompt):
	api_key = os.getenv("GEMINI_API_KEY")
	if not api_key:
		raise EnvironmentError("GEMINI_API_KEY is not set")

	genai.configure(api_key=api_key)

	model = genai.GenerativeModel("gemini-3.1-flash-001")
	response = model.generate_content(
		[
			"Return ONLY valid JSON.",
			prompt,
		]
	)

	text = response.text.strip()

	try:
		return json.loads(text)
	except json.JSONDecodeError:
		return {
			"error": "Invalid JSON response",
			"raw_response": text,
		}


if __name__ == "__main__":
	query = "List 3 benefits of Python for data science."
	result = get_json_response(query)
	print(result)
