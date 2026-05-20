from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import requests
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")

@app.route('/weather', methods=['POST'])
def get_weather_advice():
    data=request.get_json()

    location=data['location']
    date=data['date']
    age=data['age']
    gender=data['gender']
    purpose=data['purpose']

    prompt=f"""
    用户信息
    - 城市位置:{location}
    - 今天日期:{date}
    - 年龄:{age}
    - 性别:{gender}
    - 运动目的:{purpose}
    请注明信息仅供参考，以自身身体情况为准。
    """

    response=requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization":f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type":"application/json"
        },    
        
        json={
            "model": "anthropic/claude-3-haiku",
            "messages":[{"role":"user","content":prompt}]
        }
    )
    result = response.json()
    print("status:", response.status_code)
    print("result:", result)                     

    result=response.json()
    print(result)
    advice=result['choices'][0]['message']['content']                    

    return jsonify({"advice":advice})

if __name__=='__main__':
    app.run(debug=True)           