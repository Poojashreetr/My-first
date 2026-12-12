import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
def save_question(q):
    con = sqlite3.connect("chat.db")
    con.execute("CREATE TABLE IF NOT EXISTS chats (question TEXT)")
    con.execute("INSERT INTO chats VALUES (?)", (q,))
    con.commit()
    con.close()

answers = {
    "fees": "BCA AI & ML Fees at Kodagu University, Chikkaluvara College: Rs. 32,000 per year. Admission fee extra Rs. 1,000.",
    "admission": "Admission is open at Kodagu University, Chikkaluvara College! PUC with 55% is compulsory. Documents: Marks card, Aadhar, Photo.",
    "courses": "We offer BCA AI & ML at Kodagu University, Chikkaluvara College. This is a 3-year degree course focused on Artificial Intelligence and Machine Learning.",
    "hostel": "Hostel is available! Separate for Boys & Girls. Fees: Rs. 20,000 per year, Food included.",
    "placement": "Placement is 90%! Top package 6 LPA. Companies like  Infosys, Wipro visit our college.",
    "timing": "College timing: 9 AM to 4 PM. Saturday half day.",
    "contact": "Contact Kodagu University, Chikkaluvara College: Call 98765 43210, Email: college@gmail.com",
    "university": "This college is affiliated to Kodagu University, located at Chikkaluvara.",
    "bca": "BCA AI & ML is a 3-year course. You will learn Python, AI, Machine Learning, Data Science.",
    "scholarship": "Yes! Scholarship available! SC/ST, OBC, and Merit students get scholarship. Apply with Income Certificate.",
    "documents": "For Admission you need: PUC Marks Card, SSLC Marks Card, Aadhar Card, Transfer Certificate, 4 Photos.",
    "bus": "Yes! College Bus available from Madikeri, Gonikoppal, Kushalnagar, Virajpet. Bus fees Rs. 15,000 per year.",
    "uniform": "Yes! Uniform is compulsory. 2 sets given by college. Cost Rs. 2,500.",
    "exam": "Semester exams in November and April. Internal exams every month.",
    "library": "Library open 9 AM to 5 PM. 10,000+ books, Computer Lab, Free WiFi available.",
    "sports": "Yes! Cricket, Football, Kabaddi, Volleyball available. Sports Day every year.",
    "vice chancellor":" Dr. Ashok Sangappa Alur. You can meet from 11 AM to 1 PM.",
}

HTML = """
<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
<style>
body{font-family:Arial;background:#eef2f7;margin:0}
.top{background:linear-gradient(90deg,#0f2a5a,#1e5aa8);color:white;padding:15px;font-size:19px;font-weight:bold}
.box{padding:15px;height:70vh;overflow:auto}
.msg{background:white;padding:10px;border-radius:10px;margin:8px;max-width:85%}
.me{background:#dcf8c6;margin-left:auto;text-align:right}
.input{position:fixed;bottom:0;width:100%;display:flex;background:white;padding:10px}
input{flex:1;padding:12px;border-radius:20px;border:1px solid #ccc}
button{background:#1e5aa8;color:white;border:none;padding:12px 20px;border-radius:20px;margin-left:5px}
</style></head>
<body>
<div class='top'>🎓 Kodagu University - Chikkaluvara College | BCA AI & ML Chatbot</div>
<div class='box' id='box'><div class='msg'>Hi! 👋 Welcome to Kodagu University, Chikkaluvara College. Ask me about Fees, Admission, Courses, Hostel, Placement, vice chancellor, Scholarship, contact,  Documents, Bus, Uniform, Exam, Library, Sports!</div></div>
<div class='input'><input id='q' placeholder='Type here...'><button onclick='send()'>Send ➤</button></div>
<script>
async function send(){
let q=document.getElementById('q').value;
if(!q) return;
let box=document.getElementById('box');
box.innerHTML+="<div class='msg me'>"+q+"</div>";
document.getElementById('q').value='';
let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:q})});
let d=await r.json();
box.innerHTML+="<div class='msg'>"+d.reply+"</div>";
}
</script></body></html>
"""

@app.route('/')
def home():
    return HTML
@app.route('/chat', methods=['GET','POST'])
def chat():
    if request.method == 'GET':
        return HTML
    data = request.get_json()
    msg = data.get('message','').lower()
    save_question(msg)
    for key in answers:
        if key in msg:
            return jsonify({"reply": answers[key]})
    return jsonify({"reply": "Sorry, I did not understand. Please ask about Fees, Admission, Courses, Hostel, Placement!"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)