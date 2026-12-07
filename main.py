
from flask import Flask, request, render_template
import random
from datetime import datetime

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

    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "")

    # 占い結果の初期値
    result = 1
    result_message = "入力不備で占えませんでした"

    try:
        # 名前と生年月日の入力確認
        if name and birthday:

            # 現在の日付をyyyyMMddの整数に変換
            today = int(datetime.now().strftime("%Y%m%d"))

            # 生年月日をyyyyMMddの整数に変換
            birth = int(
                datetime.strptime(birthday, "%Y-%m-%d").strftime("%Y%m%d")
            )

            # 日付の差の絶対値を計算
            difference = abs(today - birth)

            # 日付の差に名前の文字数を掛ける
            calculation = difference * len(name)

            # 計算結果を5で割った余りを使って占い結果を決定
            results = [5, 1, 3, 2, 4]
            result = results[calculation % 5]

            # 占い結果に応じたメッセージ
            messages = {
                1: "大吉！今日は最高の一日になりそうです。",
                2: "中吉！物事が順調に進みそうです。",
                3: "小吉！小さな幸運が訪れそうです。",
                4: "吉！落ち着いて行動すると良いでしょう。",
                5: "凶！今日は慎重に行動しましょう。"
            }

            result_message = messages[result]

    except (ValueError, TypeError):
        # 日付を正しく変換できない場合
        result = 1
        result_message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday,
        result=result,
        result_message=result_message
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
