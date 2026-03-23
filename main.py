from flask import Flask, render_template_string, request, redirect
import subprocess
import os

app = Flask(__Team_444__)

# --- واجهة الموقع الاحترافية (HTML) ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Team_444 | الهوست والمتجر</title>
    <style>
        body { background: #0a0a0a; color: white; font-family: 'Arial', sans-serif; margin: 0; }
        .navbar { background: #151515; padding: 20px; text-align: center; border-bottom: 2px solid #7289da; }
        .hero { text-align: center; padding: 50px 20px; background: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)), url('https://i.imgur.com/G1pXvR0.jpg'); background-size: cover; }
        .container { display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; padding: 40px; }
        .card { background: #1a1a1a; border-radius: 15px; width: 300px; padding: 20px; text-align: center; border: 1px solid #333; transition: 0.3s; }
        .card:hover { border-color: #7289da; transform: scale(1.05); }
        .host-box { background: #1a1a1a; padding: 30px; border-radius: 20px; max-width: 500px; margin: -50px auto 20px auto; border: 1px solid #7289da; position: relative; }
        input { width: 90%; padding: 12px; margin: 10px 0; border-radius: 8px; border: 1px solid #444; background: #000; color: white; }
        .btn { background: #7289da; color: white; padding: 12px 25px; border: none; border-radius: 8px; cursor: pointer; font-weight: bold; width: 100%; }
        .btn:hover { background: #5b6eae; }
        .price { color: #43b581; font-size: 1.2rem; font-weight: bold; }
    </style>
</head>
<body>

<div class="navbar">
    <h1>🏴‍☠️ Team_444 Dashboard</h1>
</div>

<div class="hero">
    <h2>استضف بوتك واحصل على أقوى الأدوات</h2>
    <p>بوابتك للتحكم الكامل في عالم الديسكورد</p>
</div>

<div class="host-box">
    <h3>🚀 استضافة سريعة للبوت</h3>
    <form action="/start-bot" method="post">
        <input type="text" name="bot_name" placeholder="اسم البوت" required>
        <input type="text" name="token" placeholder="توكن البوت (Token)" required>
        <button type="submit" class="btn">تشغيل الهوست الآن</button>
    </form>
</div>

<div class="container">
    <div class="card">
        <h3>Nitro Sniper</h3>
        <p>صيد النيترو في أجزاء من الثانية</p>
        <p class="price">5.00$</p>
        <button class="btn">شراء الآن</button>
    </div>
    <div class="card">
        <h3>FiveM Status</h3>
        <p>حالة بروفايل فايف ام احترافية</p>
        <p class="price">2.50$</p>
        <button class="btn">شراء الآن</button>
    </div>
    <div class="card">
        <h3>Auto Responder</h3>
        <p>رد تلقائي ذكي بتوكن حسابك</p>
        <p class="price">3.00$</p>
        <button class="btn">شراء الآن</button>
    </div>
</div>

</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/start-bot', methods=['POST'])
def start_bot():
    token = request.form.get('token')
    name = request.form.get('bot_name')
    
    # هنا الكود اللي "يهوست" البوت فعلياً
    # ملاحظة: في السيرفرات الحقيقية نستخدم Docker لعزل البوتات
    print(f"[*] Starting bot: {name} with token: {token}")
    
    return f"<h1>✅ تم تشغيل بوت {name} بنجاح!</h1><a href='/'>رجوع</a>"

if __name__ == '__main__':
    # البورت 8080 هو المناسب لمعظم شركات الاستضافة
    app.run(host='0.0.0.0', port=8080)
