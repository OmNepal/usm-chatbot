import openai
from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
   
load_dotenv()

app = Flask(__name__)


# Set your OpenAI API key here
openai.api_key = os.environ.get("API_KEY")


# Define topic links for quick reference
topic_links = {
    "CS program": "https://catalog.usm.edu/preview_program.php?catoid=35&poid=17704&hl=computer+science",
    "CS event": "https://www.eventbrite.com/e/hatchathon-2024-tickets-1033989649877",
    "admissions": "https://www.usm.edu/admissions/apply.php",
    "financial aid": "https://www.usm.edu/financial-aid/spring-2025.php",
    "faculty": "https://www.usm.edu/university/faculty-staff.php",
    "tuition fee": "https://www.usm.edu/undergraduate-admissions/costs-scholarships.php",
    "housing": "https://www.usm.edu/housing-residence-life/index.php",
    "scholarship": "https://www.usm.edu/undergraduate-scholarships/index.php"
}


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.form['user_message']
        bot_reply = ""


        # Set context for USM to ensure responses are tailored to USM
        context = "You are a helpful assistant at the University of Southern Mississippi (USM). You only provide information about USM-related topics such as the Computer Science degree, events, admissions, campus life, financial aid, and more. Please answer all questions in the context of USM. For every message from the user about USM, you will provide a summary of information about that topic that you can find in the USM website (https://www.usm.edu/). You do not need to include any link!"


        # Combine context with user input to generate a response
        prompt = f"{context}\n\nUser: {user_message}\nAssistant:"


        # Generate a response using OpenAI's Chat model
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # Ensure the use of the chat model
            messages=[{"role": "system", "content": context},
                      {"role": "user", "content": user_message}],
            max_tokens=150,
            temperature=0.7,
        )


        bot_reply = response['choices'][0]['message']['content'].strip()


        # Check if the user's message is about CS events and add details about Hatchathon 2024
        if "cs events" in user_message.lower() or "computer science events" in user_message.lower():
            bot_reply += """
            <br><br>
            Currently, an exciting event is underway: Hatchathon 2024! It is a hackathon focused on bringing together students to collaborate on solving real-world problems through technology. With $5,000 in cash prizes and more, it's an incredible opportunity to showcase your skills, collaborate with others, and make an impact.
            """


        # Check if the user's message matches a specific topic and append the clickable link
        for topic, link in topic_links.items():
            if topic.lower() in user_message.lower():
                bot_reply += f'<br><br>For more details, visit: <a href="{link}" target="_blank">{link}</a>'


        return jsonify({'response': bot_reply})


    except Exception as e:
        return jsonify({'response': f"Error generating response: {str(e)}"})


if __name__ == '__main__':
    app.run(debug=True)


