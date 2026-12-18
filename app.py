import json
from flask import Flask, Response, request
from flask_cors import CORS
from generator_core import AccountGenerator
from like_engine import LikeEngine

app = Flask(__name__)
CORS(app)
app.json.sort_keys = False


def make_json_response(data: dict, status_code: int = 200) -> Response:
    body = json.dumps(data, indent=2, ensure_ascii=False)
    return Response(body, status=status_code, mimetype="application/json; charset=utf-8")


@app.route("/", methods=["GET"])
def root():
    return make_json_response({
        "service": "Free Fire OB56 Guest Account Generator & Like API (Vercel Ready)",
        "developer": "riad vai",
        "status": "online",
        "endpoints": {
            "generate": "/gen?count=1&region=BD",
            "like": "/like?target_uid=3006053690&count=5&region=BD"
        }
    })


@app.route("/gen", methods=["GET", "POST"])
@app.route("/generate", methods=["GET", "POST"])
def generate_accounts():
    payload = {}
    if request.is_json:
        payload = request.get_json(silent=True) or {}
    elif request.form:
        payload = request.form.to_dict()

    raw_count = payload.get("count") or request.args.get("count") or 1
    region = str(payload.get("region") or request.args.get("region") or "BD").strip().upper()
    prefix = str(payload.get("prefix") or request.args.get("prefix") or "xip").strip()

    try:
        count = int(raw_count)
        count = max(1, min(10, count))
    except (ValueError, TypeError):
        count = 1

    try:
        accounts_raw = AccountGenerator.generate_batch(count=count, region=region, prefix=prefix)
        formatted_accounts = []
        for acc in accounts_raw:
            formatted_accounts.append({
                "uid": str(acc.get("uid", "")),
                "name": str(acc.get("name", "")),
                "password": str(acc.get("password", "")),
                "account_id": str(acc.get("account_id", "")),
                "access_token": str(acc.get("access_token", "")),
                "jwt_token": str(acc.get("jwt_token", "")),
                "region": str(acc.get("region", region)),
                "level": int(acc.get("level", 15)),
                "status": str(acc.get("status", "ACTIVE")),
                "date_created": str(acc.get("date_created", ""))
            })

        return make_json_response({
            "status": "success",
            "developer": "riad vai",
            "count": len(formatted_accounts),
            "region": region,
            "prefix": prefix,
            "accounts": formatted_accounts
        }, 200)

    except Exception as err:
        return make_json_response({
            "status": "error",
            "developer": "riad vai",
            "message": str(err)
        }, 500)


@app.route("/like", methods=["GET", "POST"])
@app.route("/send_like", methods=["GET", "POST"])
def send_like_api():
    payload = {}
    if request.is_json:
        payload = request.get_json(silent=True) or {}
    elif request.form:
        payload = request.form.to_dict()

    target_uid = payload.get("target_uid") or payload.get("uid") or request.args.get("target_uid") or request.args.get("uid")
    raw_count = payload.get("count") or request.args.get("count") or 1
    region = str(payload.get("region") or request.args.get("region") or "BD").strip().upper()

    if not target_uid:
        return make_json_response({
            "status": "error",
            "developer": "riad vai",
            "message": "target_uid is required"
        }, 400)

    try:
        count = int(raw_count)
        count = max(1, min(10, count))
    except (ValueError, TypeError):
        count = 1

    try:
        target_uid_int = int(target_uid)
        results = LikeEngine.send_likes(target_uid=target_uid_int, count=count, region=region)
        return make_json_response({
            "status": "success",
            "developer": "riad vai",
            "target_uid": str(target_uid_int),
            "count": len(results),
            "region": region,
            "sender_min_level": 14,
            "results": results
        }, 200)

    except Exception as err:
        return make_json_response({
            "status": "error",
            "developer": "riad vai",
            "message": str(err)
        }, 500)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, debug=False)
