from flask import Flask, request, jsonify
import os

# Secret key để TradingView gửi webhook an toàn
WEBHOOK_SECRET = "MY_SECRET_KEY"

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    secret = request.headers.get('X-WEBHOOK-SECRET')
    if secret != WEBHOOK_SECRET:
        return jsonify({"status":"error","message":"Forbidden"}), 403

    try:
        data = request.get_json()
        print("📩 Nhận dữ liệu:", data)

        # TODO: Gọi API MEXC để đặt lệnh ở đây
        # symbol = data.get("symbol")
        # side = data.get("side")
        # quantity = data.get("quantity")

        return jsonify({"status":"success","received":data}), 200
    except Exception as e:
        print("❌ Lỗi:", str(e))
        return jsonify({"status":"error","message": str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
