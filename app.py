from flask import Flask, render_template, request, jsonify
import openai

app = Flask(__name__)

# Replace with your actual OpenAI API key
openai.api_key = "YOUR_OPENAI_API_KEsk-proj-z55g34ZmSPjrZ6PCS4bvwG9C9_ZOdqlOCy43fFa-T5v12L8vYrz5Im5AAT0nffom-dInOjmaqJT3BlbkFJqSzEkDPc_2ECVS-EbmDhqOeNAnvoEof5zHIwdxb3bs5ED1C0bQQKaO2F1tTsEicTmpHRqMn8MA"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    data = request.get_json()
    user_prompt = data.get("prompt")

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert AI coding assistant."},
                {"role": "user", "content": user_prompt}
            ]
        )

        ai_answer = response.choices[0].message.content.strip()
        return jsonify({"answer": ai_answer})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
