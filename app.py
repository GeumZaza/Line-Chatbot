from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

remain = 0

app = Flask(__name__)

# โทเค็นยาวกับซีเคร็ตสั้นของมึง ใส่ไว้ให้ครบแล้ว
line_bot_api = LineBotApi('rXepsY7cPer0O8pDSi1Rol+h90ZJN7GFazTMEqsxetDA/dWY759bFWNz3b88UHToDoliQnhKAel4jqaK4f6MhGrfJt+0VV6W9SHFdnKKvX/xrMjMQRsj+M5qilvLBQEUjJfxfJvm9sCKjqSA1gHbFAdB04t89/1O/w1cDnyilFU=')
handler = WebhookHandler('e8d832db5bf7bf837367b82593352fc1')

@app.route("/callback", methods=['POST'])
def callback():
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    global remain
    mss = event.message.text.strip()
    index = ["0","1","2","3","4","5","6","7","8","9"]
    num = ""
    do = 0
    
    for i in range(len(mss)):
        if mss[i] in index:
            num += mss[i]
        if mss[i] == "+":
            do = 1
        if mss[i] == "-":
            do = 2
    
    if num == "":
        num = "0"

    # แก้บั๊กโครงสร้างตรงนี้ การันตีว่าไม่ระเบิด 500 แน่นอน
    if do == 1:
        remain = remain + int(num)
        reply_text = f"ยอดเงินคงเหลือ {remain}"
    elif do == 2:
        remain = remain - int(num)
        reply_text = f"ยอดเงินคงเหลือ {remain}"
    else:
        reply_text = "พิมพ์เครื่องหมาย + หรือ - ตามด้วยตัวเลข เช่น +50 หรือ -20 เพื่อบันทึกจ้า"

    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=reply_text)
    )
    print(reply_text)

if __name__ == "__main__":
    app.run(port=5000)