from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import akshare as ak

app = Flask(__name__)
CORS(app)

# 路由：访问首页
@app.route('/')
def index():
    return render_template('index.html')

# 路由：API 接口
@app.route('/api/stock', methods=['GET'])
def get_stock():
    code = request.args.get('code')
    if not code:
        return jsonify({"error": "请输入股票代码"}), 400
    try:
        # 获取数据逻辑与之前一致
        df = ak.stock_individual_fund_flow_rank(indicator="今日")
        stock_data = df[df['代码'] == code]
        if stock_data.empty:
            return jsonify({"error": "未找到相关股票数据"}), 404
        
        data = stock_data.iloc[0]
        result = {
            "name": str(data['名称']),
            "change": f"{data['涨跌幅']}%",
            "inflow_today": str(data['今日主力净流入-净额']),
            "inflow_3d": str(data['3日主力净流入-净额']),
            "inflow_5d": str(data['5日主力净流入-净额']),
            "inflow_10d": str(data['10日主力净流入-净额'])
        }
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run()