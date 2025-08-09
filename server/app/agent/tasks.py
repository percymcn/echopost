from celery import Celery
import os, requests, json

celery = Celery(__name__)
celery.conf.update(
    broker_url=os.getenv("CELERY_BROKER_URL"),
    result_backend=os.getenv("CELERY_RESULT_BACKEND", os.getenv("CELERY_BROKER_URL")),
    timezone=os.getenv("CELERY_TIMEZONE", "UTC"),
    beat_schedule={
        "echo-demo-every-2min": {
            "task": "agent.echo",
            "schedule": 120.0,
        }
    },
)

@celery.task(name="agent.echo")
def echo_task():
    # call your AutoOps agent just to prove end-to-end
    base = os.getenv("OPS_AGENT_BASE")
    if not base:
        return {"ok": False, "why": "OPS_AGENT_BASE not set"}
    payload = {"name":"echopost-demo","script":"echo '[echopost] hello' && python3 -V"}
    try:
        r = requests.post(f"{base}/run", headers={"Content-Type":"application/json"}, data=json.dumps(payload), timeout=20)
        r.raise_for_status()
        return {"ok": True, "agent": r.json()}
    except Exception as e:
        return {"ok": False, "err": str(e)}
