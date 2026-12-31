from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
FILE = "dictionary.json"


def load_dictionary():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}

def save_dictionary(dictionary):
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(dictionary, file, ensure_ascii=False, indent=4)

@app.route('/add', methods=['GET'])
def add_word():
    en = request.args.get('en')
    fi = request.args.get('fi')

    if not en or not fi:
        return jsonify({"error": "Both en and fi parameters are required"}), 400

    dictionary = load_dictionary()

    dictionary[en] = fi

    save_dictionary(dictionary)

    return jsonify({
        "message": "Word added successfully",
        "en": en,
        "fi": fi
    })


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000)