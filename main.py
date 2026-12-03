@app.route('/janken/play', methods=["POST"])
def janken_play():

    name = request.form.get("name")

    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)

    cpu = random.choice(["rock", "scissor", "paper"])

    if hand == cpu:
        result_message = "あいこ"

    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)

        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)

        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)

        else:
            result_message = "後出しはダメです。"

    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu
    )
