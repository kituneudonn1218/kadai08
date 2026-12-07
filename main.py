
from flask import Flask, request, render_template
import random

app = Flask(__name__)

# トップページ
@app.route('/')
def index():
    return render_template('index.html')


# じゃんけん入力画面
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# じゃんけん実行
@app.route('/janken/play', methods=["POST"])
def janken_play():

    name = request.form.get("name")

    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)

    # 接待モードの確認
    is_settai = request.form.get("is_settai")

    if is_settai:
        if hand is None:
            hand = "rock"

        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    # 勝敗判定
    is_win = False

    if hand == cpu:
        result_message = "あいこ"

    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        else:
            result_message = "後出しはダメです。"

    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )


# 占い入力画面
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 占い実行
@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    name = request.form.get("name")
    birthday = request.form.get("birthday")

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
