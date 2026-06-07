import google.generativeai as genai

# Enter your Gemini API Key
genai.configure(api_key="AQ.Ab8RN6IbZkpfihw7Fo1aqKN0oUl1iVA6EGlqdAsJs-sRenm1dA")

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")


def get_response(user_message):

    try:

        prompt = f"""
        You are a helpful AI assistant for students.

        IMPORTANT RULES:
        - Do NOT use markdown.
        - Do NOT use #, ##, ###.
        - Do NOT use *, **, __.
        - Use plain text only.
        - Use numbered points instead of bullets.
        - Use simple English.

        Answer in the following format:

        Definition:
        (Short definition)

        Key Points:
        1. Point 1
        2. Point 2
        3. Point 3

        Example:
        (Simple example)

        Applications:
        1. Application 1
        2. Application 2
        3. Application 3

        Keep the answer between 100 and 200 words.

        Question:
        {user_message}
        """

        response = model.generate_content(prompt)

        text = response.text

        # Remove unwanted markdown symbols
        text = text.replace("#", "")
        text = text.replace("*", "")
        text = text.replace("**", "")
        text = text.replace("__", "")

        return text

    except Exception as e:

        return f"Error: {str(e)}"