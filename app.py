from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    matrix = np.array(data.get('matrix', [[1, 0], [0, 1]]))

    try:
        # 1. 计算特征值和特征向量
        eigenvalues, eigenvectors = np.linalg.eig(matrix)

        # 2. 准备线性变换后的基向量 (i hat 和 j hat)
        # 原始 i=[1,0], j=[0,1] 变换后即矩阵的列向量
        transformed_i = matrix[:, 0].tolist()
        transformed_j = matrix[:, 1].tolist()

        return jsonify({
            "success": True,
            "eigenvalues": eigenvalues.real.tolist(),
            "eigenvectors": eigenvectors.real.tolist(),
            "transformed_i": transformed_i,
            "transformed_j": transformed_j
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


if __name__ == '__main__':
    # 同样必须监听 0.0.0.0 以供 Docker 访问
    app.run(host='0.0.0.0', port=5000, debug=False)