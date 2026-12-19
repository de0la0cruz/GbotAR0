
import json, urllib.request, sys
D="/workspace/handover-20261216/"
R="/workspace/handover-20261216-qwen-raw/"
def call(name, prompt):
    body=json.dumps({"model":"qwen2.5-3b-hf:latest","prompt":prompt,"stream":False,"options":{"temperature":0.2,"num_ctx":8192,"num_predict":2500}}).encode()
    req=urllib.request.Request("http://localhost:11434/api/generate",data=body,headers={"Content-Type":"application/json"})
    out=json.load(urllib.request.urlopen(req,timeout=600))
    open(R+name+".txt","w").write(out["response"])
    open(R+name+".meta.json","w").write(json.dumps({k:out.get(k) for k in ("model","prompt_eval_count","eval_count","total_duration")}))
    print(name, "prompt_tokens", out.get("prompt_eval_count"), "out_tokens", out.get("eval_count"))
rd=lambda f: open(D+f).read()
style="Write in plain, warm language for Edgar, with no internal jargon. Use only the facts given; do not add facts, guesses or advice. Output markdown only."
call("01-intro", "You are writing parts of a handover document titled \"Handover for Dec 16: paused routines and idle lanes\".\n"+style+"\nWrite: (a) a short opening paragraph of 3-5 sentences that states plainly that the stop order was issued at 5:02 PM ET on Dec 15 (and mentions the earlier 4:21 PM \"stop all agents\"), and gives the routine and lane counts; (b) a section headed \"## Relay's own state\".\n\n"+rd("facts-intro.txt"))
call("02-routines", "You are writing a section of a handover document.\n"+style+"\nWrite a section headed \"## Relay's 27 paused routines\" with one sentence of introduction including the counts, then a markdown table with columns: # | Routine | What it does | Schedule | Last run | Before the stop. Copy every routine exactly once, all 27, keeping names, schedules and last-run times as given. In the last column write \"Active\" or \"Already dormant\".\n\n"+rd("facts-routines.txt"))
call("03-lanes-1", "You are writing part of a section of a handover document about the agent lanes.\n"+style+"\nWrite markdown table rows (no header) for these 5 lanes, with columns: Lane | What it was working on before the stop | Left unfinished or dropped | Routines it paused | Now. Use the lane names: Email, Latest, AGNG2, REGEX, Queue. Keep each cell to one or two short sentences.\n\n"+rd("facts-lanes-1.txt"))
call("04-lanes-2", "You are writing part of a section of a handover document about the agent lanes.\n"+style+"\nWrite markdown table rows (no header) for these 5 lanes, with columns: Lane | What it was working on before the stop | Left unfinished or dropped | Routines it paused | Now. Use the lane names: Status, Voice, Pornotheologist, Fotos, Co-Parenting. Keep each cell to one or two short sentences.\n\n"+rd("facts-lanes-2.txt"))
call("05-decisions", "You are writing parts of a handover document.\n"+style+"\nWrite a section headed \"## Decisions waiting on you\" as a numbered list, then a section headed \"## Standing rules as of tonight\" as a numbered list of the six rules.\n\n"+rd("facts-intro.txt")+"\n\n"+rd("facts-standing-rules.txt"))
