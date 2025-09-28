from flask import Flask, request, render_template, jsonify
import numpy as np
# from flask_cors import CORS

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("matrix_calc.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    matrix_a = data.get("matrixA", [])
    matrix_b = data.get("matrixB", [])
    operation = data.get("operation", "")

    try:
        A = np.array(matrix_a, dtype=float)
        B = np.array(matrix_b, dtype=float)

        # Perform operation
        if operation == "add":
            if A.shape != B.shape:
                return jsonify({"error": "Addition requires same-sized matrices"}), 400
            result = (A + B).tolist()

        elif operation == "subtract":
            if A.shape != B.shape:
                return jsonify({"error": "Subtraction requires same-sized matrices"}), 400
            result = (A - B).tolist()

        elif operation == "multiply":
            if A.shape[1] != B.shape[0]:
                return jsonify({"error": "Multiplication requires cols(A) = rows(B)"}), 400
            result = (A @ B).tolist()

        elif operation == "Transpose":
            result = A.T.tolist()

        elif operation == "Inverse":
            if A.shape[0] != A.shape[1]:
                return jsonify({"error": "Inverse only possible for square matrices"})
            det = np.linalg.det(A)
            if det == 0:
                return jsonify({"error": "Matrix A is singular, no inverse"})
            result = np.linalg.inv(A).tolist()

        else:
            return jsonify({"error": "Invalid operation"}), 400

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
