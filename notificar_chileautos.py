import csv
import json
import os
import urllib.request

token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
chat_id = os.environ.get("TELEGRAM_CHAT_ID", "")

if not token or not chat_id or not os.path.exists("resultado.csv"):
    raise SystemExit(0)

with open("resultado.csv", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f, delimiter=";"))

ok_rows = [r for r in rows if r.get("veredicto") == "OK"]
if not ok_rows:
    print("Sigue bloqueada; no se envía alerta.")
    raise SystemExit(0)

lines = ["🚗 Chileautos habilitado en GitHub Actions"]
for r in ok_rows:
    lines.append(f"• {r.get('titulo', '')} ({r.get('estado', '')}) - {r.get('url', '')}")

payload = json.dumps({
    "chat_id": chat_id,
    "text": "\n".join(lines),
}).encode("utf-8")

req = urllib.request.Request(
    f"https://api.telegram.org/bot{token}/sendMessage",
    data=payload,
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(req, timeout=10) as resp:
    resp.read()
print("Alerta enviada a Telegram.")
