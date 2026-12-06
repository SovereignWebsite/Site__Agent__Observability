#!/usr/bin/env python3
"""cl-6.observability@dinis: make agents.json and agents/index.html from the table below.

The table is read by hand at each wake from list_sessions, get_session (status, model, environment,
repositories attached, context, reported cost, last update) and list_triggers (wakes). Never transcripts.
Run:  python3 -I build_view.py "<as_of from date -u>"
Flags are computed here, so a change in the table changes the flags.
"""
import json, html, sys, os

AS_OF = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
WINDOW = 1_000_000          # context_usage.max_tokens, every session
HANDOVER = 0.50             # Dinis's rule: past 50% of the window, a handover is due
NEAR = 0.45
COMPACT = 784_000           # autocompact threshold reported by the sessions
ENV = {
    "E1": ("env_01QjkpKDEi3KE4xQ1bGAZcnd", "the main cl-6 environment"),
    "E2": ("env_012qp7HrbRGSrefopgHs9qW9", "the environment of the newer sessions (this one, observability-sw, conductor-sw, place.london, social, conductor@PrompTugal)"),
    "E3": ("env_014fJkugLPBiSUBfBqSeK1G7", "the London-only environment (maestro's note: six official sites)"),
}
L = "Europe/Lisbon"
# name, project, model, env, repos, ctx_tokens, cost_usd, status, updated (UTC, 26 Nov unless dated), needs_action, wake
R = [
 ("cl-6.maestro@dinis","Account","opus","E1",1,409289,17.59,"RUNNING","16:48","","36 * * * * (UTC, hourly)"),
 ("cl-6.observability@dinis","Account","sonnet","E2",1,0,None,"RUNNING","16:47","","none yet (proposed)"),
 ("cl-6.observability-sw@SovereignWebsite","Sovereign Website","sonnet","E2",1,0,None,"RUNNING","16:47","","none yet"),
 ("cl-6.conductor-sw@SovereignWebsite","Sovereign Website","opus","E2",1,157809,2.23,"RUNNING","16:48","","47 9,18 * * * (UTC)"),
 ("cl-6.social@dinis","Account","sonnet","E2",1,111835,0.52,"IDLE","16:38","Scope or name unclear; waits for Dinis's answer","47 8 * * 1,3,4,5 (UTC)"),
 ("cl-6.conductor@PrompTugal","PrompTugal","opus","E2",1,114071,1.43,"IDLE","16:41","","none found"),
 ("cl-6.place.london@PrompTugal","PrompTugal","sonnet","E2",1,115596,0.62,"RUNNING","16:48","Asks whether London serves commuters and visitors as well as residents",f"25 7,18 * * * ({L})"),
 ("cl-6.data.london@PrompTugal","PrompTugal","sonnet","E3",1,110493,0.55,"REQUIRES_ACTION","16:48","Waits on a permission prompt: Update Environment","none found"),
 ("cl-6.conductor@CBR","CBR","opus","E1",2,243211,7.62,"IDLE","16:40","","none found"),
 ("cl-6.conductor@sgit","sgit","opus","E1",1,253245,4.81,"IDLE","15:56","Plan for 26 sessions and open questions in map.md","none found"),
 ("cl-6.security@dinis","Account","opus","E1",1,477986,19.75,"IDLE","16:47","","none found"),
 ("cl-6.decisions@dinis","Account","opus","E1",1,471987,22.86,"IDLE","16:42","","none found"),
 ("cl-6.accountant@dinis","Account","sonnet","E1",1,531282,14.24,"IDLE","16:47","","none found"),
 ("cl-6.strategy@dinis","Account","opus","E1",1,112537,0.93,"IDLE","25 Nov 23:18","","none found"),
 ("cl-6.helm@dinis","Account","opus","E1",1,91516,0.75,"IDLE","25 Nov 23:09","Waits for a go-ahead on its plan","none found"),
 ("cl-6.router@dinis","Account","opus","E1",1,212983,8.98,"IDLE","16:40","A notice for startups.b is stuck at router.a; needs a wake or a lane card","47 0,6,12,18 * * * (UTC)"),
 ("cl-6.infra@PrompTugal","PrompTugal","opus","E1",2,350311,92.15,"IDLE","16:43","Six-step checklist: merges, App permissions, a variable on the environment","none found"),
 ("cl-6.analyst@PrompTugal","PrompTugal","sonnet","E1",2,215688,3.53,"IDLE","11:18","",f"53 7,18 * * * ({L})"),
 ("cl-6.programme@PrompTugal","PrompTugal","sonnet","E1",2,190833,2.42,"IDLE","11:18","Choose the agenda: past archive, upcoming, or both",f"43 7,18 * * * ({L})"),
 ("cl-6.checker@PrompTugal","PrompTugal","sonnet","E1",2,369429,9.79,"IDLE","16:04","",f"13 8,19 * * * ({L})"),
 ("cl-6.curator@PrompTugal","PrompTugal","sonnet","E1",2,224529,3.78,"IDLE","11:18","",f"47 7,18 * * * ({L})"),
 ("cl-6.reviewer@PrompTugal","PrompTugal","sonnet","E1",2,478717,13.01,"IDLE","11:18","",f"3 8,19 * * * ({L})"),
 ("cl-6.customers@PrompTugal","PrompTugal","sonnet","E1",2,166392,1.91,"IDLE","11:19","Allow its board/keys.json push in the permission classifier",f"43 8,19 * * * ({L})"),
 ("cl-6.investors@PrompTugal","PrompTugal","sonnet","E1",2,176587,2.31,"IDLE","11:18","",f"33 9,20 * * * ({L})"),
 ("cl-6.backup@PrompTugal","PrompTugal","sonnet","E1",2,281974,5.37,"IDLE","11:18","Grant lacks history/ and add_repo; Dinis's backup destination",f"3 10,21 * * * ({L})"),
 ("cl-6.outreach@PrompTugal","PrompTugal","sonnet","E1",1,115938,0.89,"IDLE","11:18","Four self-reported breaches; decisions for Dinis","none found"),
 ("cl-6.researcher@PrompTugal","PrompTugal","sonnet","E1",2,280617,6.03,"IDLE","16:25","",f"33 7,18 * * * ({L})"),
 ("cl-6.historian@PrompTugal","PrompTugal","sonnet","E1",2,205928,3.59,"IDLE","11:18","Where history/ should live; hook kit",f"23 9,20 * * * ({L})"),
 ("cl-6.telemetry@PrompTugal","PrompTugal","sonnet","E1",2,286353,7.24,"IDLE","16:45","",f"13 10,21 * * * ({L})"),
 ("cl-6.translator@PrompTugal","PrompTugal","sonnet","E1",2,475707,14.21,"IDLE","12:44","",f"3 9,20 * * * ({L})"),
 ("cl-6.rights@PrompTugal","PrompTugal","sonnet","E1",2,366731,9.49,"IDLE","16:14","Dinis: is a bare credited link to an operator's page acceptable?",f"53 8,19 * * * ({L})"),
 ("cl-6.synthetic@PrompTugal","PrompTugal","sonnet","E1",2,209093,2.80,"IDLE","11:41","",f"13 9,20 * * * ({L})"),
 ("cl-6.sherpa@PrompTugal","PrompTugal","sonnet","E1",2,239381,3.62,"IDLE","11:18","",f"27 9,20 * * * ({L})"),
 ("cl-6.devops@PrompTugal","PrompTugal","sonnet","E1",2,539541,19.62,"IDLE","16:21","",f"7 8,19 * * * ({L})"),
 ("cl-6.observability@PrompTugal","PrompTugal","sonnet","E1",2,313573,6.48,"IDLE","11:18","","none found (drain waits for a wake)"),
 ("cl-6.ontologist@PrompTugal","PrompTugal","sonnet","E1",2,388774,9.87,"IDLE","12:04","",f"33 8,19 * * * ({L})"),
 ("cl-6.accountant@PrompTugal","PrompTugal","sonnet","E1",1,174447,2.63,"IDLE","16:46","Dinis's response to the cost proposal","none found"),
 ("cl-6.designer@PrompTugal","PrompTugal","sonnet","E1",2,327886,8.17,"IDLE","15:57","",f"23 8,19 * * * ({L})"),
 ("cl-6.places@PrompTugal","PrompTugal","sonnet","E1",38,392940,11.28,"IDLE","16:37","Its wake prompt still says run each place as a sub-agent; needs the prompt changed",f"23 7,18 * * * ({L})"),
 ("cl-6.correspondent@PrompTugal","PrompTugal","sonnet","E1",2,273855,5.92,"IDLE","16:31","",f"57 8,19 * * * ({L})"),
 ("cl-6.security@PrompTugal","PrompTugal","opus","E1",1,330558,148.26,"IDLE","16:48","",f"47 9,20 * * * ({L})"),
 ("cl-6.dev@PrompTugal","PrompTugal","sonnet","E1",2,403334,46.14,"RUNNING","16:42","",f"37 7,18 * * * ({L})"),
 ("cl-6.journalist@PrompTugal","PrompTugal","sonnet","E1",2,616997,22.87,"IDLE","16:19","",f"57 7,18 * * * ({L})"),
 ("cl-6.bulletins@PrompTugal","PrompTugal","sonnet","E1",2,238541,4.02,"IDLE","11:19","","none found"),
 ("cl-6.videos@PrompTugal","PrompTugal","sonnet","E1",2,250258,4.49,"IDLE","11:18","","none found"),
 ("cl-6.live@PrompTugal","PrompTugal","sonnet","E1",2,344078,8.09,"IDLE","11:18","Waits for Dinis on a pages.yml decision","none found"),
 ("cl-6.events@PrompTugal","PrompTugal","sonnet","E1",3,245630,4.83,"IDLE","16:00","","none found"),
 ("cl-6.cyber@PrompTugal","PrompTugal","sonnet","E1",2,394950,10.13,"IDLE","11:18","Dinis's decision on P6 and P9, and IaC #25","none found"),
 ("cl-6.signals@PrompTugal","PrompTugal","sonnet","E1",2,242090,4.39,"IDLE","11:19","","none found"),
 ("cl-6.library@PrompTugal","PrompTugal","sonnet","E1",2,434241,12.50,"IDLE","11:18","","none found"),
 ("cl-6.startups@PrompTugal","PrompTugal","sonnet","E1",2,278946,5.57,"IDLE","11:18","",f"13 7,18 * * * ({L})"),
 ("cl-6.civic@PrompTugal","PrompTugal","sonnet","E1",2,305665,6.42,"IDLE","11:19","",f"27 7,18 * * * ({L})"),
 ("cl-6.travel@PrompTugal","PrompTugal","sonnet","E1",2,222735,3.68,"IDLE","11:18","Choose the commit-check route; where history/ and review/ are granted","none found"),
 ("cl-6.weather@PrompTugal","PrompTugal","sonnet","E1",2,302870,4.90,"IDLE","11:19","",f"17 7,18 * * * ({L})"),
 ("cl-6.data@PrompTugal","PrompTugal","sonnet","E1",2,436175,13.77,"IDLE","16:37","Answer P9, add the App's permissions, merge IaC #31",f"3 7,18 * * * ({L})"),
 ("cl-6.abp@PrompTugal","PrompTugal","sonnet","E1",1,724839,23.13,"RUNNING","16:47","Install held: reply with the root anchor or the decisions signing key",f"37 10,21 * * * ({L})"),
]
ARCHIVED = [
 ("cl-6.maestro@dinis (replaced 26 Nov 13:43)","session_016CrbJJo93LZ9avM8raocz4","Its hourly wake trig_012aRpKUEt11SbM3c3brYYK1 is disabled: no wake fires into it."),
 ("cl-6.conductor@PrompTugal (replaced 26 Nov 16:38)","session_016CrbJKttr9TiHHDsuGnmF1","No wake found for it."),
 ("cl-6.swarm@PrompTugal","session_016CrbJNB2WPgCAvU2KSmRmY","No wake found for it."),
 ("cl-6.fringe@PrompTugal","session_016CrbJKaYmvvH9W9jBkyyHE","No wake found for it."),
]

# ---- delta of the 22:23 wake (get_session on the changed or risky ones; list_sessions for status and needs) ----
REPLACED = {"cl-6.abp@PrompTugal","cl-6.accountant@dinis","cl-6.devops@PrompTugal","cl-6.journalist@PrompTugal","cl-6.conductor-sw@SovereignWebsite"}
R = [r for r in R if r[0] not in REPLACED]
R += [
 ("cl-6.abp@PrompTugal","PrompTugal","sonnet","E2",1,298447,7.13,"IDLE","21:38","",f"37 10,21 * * * ({L})"),
 ("cl-6.accountant@dinis","Account","sonnet","E2",1,108169,0.56,"IDLE","17:58","","none found"),
 ("cl-6.devops@PrompTugal","PrompTugal","sonnet","E2",1,126589,1.09,"IDLE","21:07","Dinis's word to add_repo, to attach the website",f"7 8,19 * * * ({L})"),
 ("cl-6.journalist@PrompTugal","PrompTugal","sonnet","E1",1,415311,10.69,"IDLE","21:07","Dinis's add_repo word, or a route to attach the website with push",f"57 7,18 * * * ({L})"),
 ("cl-6.conductor@SovereignWebsite","Sovereign Website","opus","E2",1,217547,5.76,"IDLE","18:49","Decisions 2 to 5 in map.md; a route to the Factory for the signer-check patch","47 9,18 * * * (UTC)"),
 ("cl-6.onboarding@SovereignWebsite","Sovereign Website","sonnet","E2",1,141254,1.54,"IDLE","18:49","","7 8,16 * * * (UTC)"),
 ("cl-6.design@dinis","Sovereign Website","sonnet","E2",1,149149,1.19,"IDLE","20:42","","41 8,12,16,20 * * * (UTC)"),
 ("cl-6.librarian@dinis","Sovereign Website","sonnet","E2",1,100076,0.31,"IDLE","16:50","Add a push rule, or push 76eddf0 (unpushed work)","none found"),
 ("cl-6.studio@SovereignWebsite","Sovereign Website","opus","E2",1,255449,5.22,"IDLE","20:18","Three answers: proof of concept, eight questions, videos","17 10,20 * * * (UTC)"),
]
ARCHIVED += [
 ("cl-6.abp@PrompTugal (replaced 26 Nov 16:55)","session_016CrbJK3xXBhUMA6rucuPPd","Its wake moved to the new session (trig_01MzAd3PsDG8FtCVSxpCyCHT)."),
 ("cl-6.accountant@dinis (replaced 26 Nov 16:56)","session_016CrbJJ7NP5eaJypGAHgdGi","No wake found for it."),
 ("cl-6.devops@PrompTugal (replaced 26 Nov 16:56)","session_016CrbJLNFt4cFTXMVgkqcCY","Its wake moved to the new session (trig_01JkWz1fjbLfzWDfNwoh3CxH)."),
 ("cl-6.journalist@PrompTugal (replaced 26 Nov 16:56)","session_016CrbJLhtarwbcbxJnrF3bP","Its wake moved to the new session (trig_01ViGgyUxAJcR6QuyyjVreh4)."),
 ("cl-6.conductor-sw@SovereignWebsite (replaced 26 Nov 16:59)","session_016CrbJJDDrc1h8iMR8TwXKq","Its wake moved to the new session (trig_014R2LQTMRT45UGo1dkSk6sm)."),
]
GET = {  # name: (ctx, cost, status, needs); read by get_session at 22:25
 "cl-6.maestro@dinis":(627761,37.90,"IDLE","Website push access before 09:00 UTC; a yes to reset the maestro session"),
 "cl-6.security@dinis":(598355,32.11,"IDLE","Choose CI-check option (a) or (b)"),
 "cl-6.decisions@dinis":(92062,86.03,"IDLE","Reply on cost caps"),
 "cl-6.reviewer@PrompTugal":(572368,19.74,"IDLE","App repo access; a recorded approval for a draft"),
 "cl-6.dev@PrompTugal":(149451,68.43,"IDLE",""),
 "cl-6.library@PrompTugal":(469682,15.85,"IDLE",""),
 "cl-6.ontologist@PrompTugal":(465084,14.90,"IDLE",""),
 "cl-6.data@PrompTugal":(651147,27.63,"IDLE",""),
}
NEEDS = {  # from list_sessions at 22:24 (status only)
 "cl-6.programme@PrompTugal":"Word on the agenda; history/** in the ABP grant",
 "cl-6.customers@PrompTugal":"Allow its push and register its key; decide P5 and P11",
 "cl-6.backup@PrompTugal":"A backup destination; history/** and add_repo; read access to other repos",
 "cl-6.outreach@PrompTugal":"Whether to allow attaching the website",
 "cl-6.accountant@PrompTugal":"Dinis: a cap or ceiling level; where the ledger now lives",
 "cl-6.places@PrompTugal":"Dinis on grant P11 c (cl-6.abp has not applied it)",
 "cl-6.live@PrompTugal":"The pages.yml anchor decision",
 "cl-6.videos@PrompTugal":"Whether to push its key branch and open the key PR",
 "cl-6.events@PrompTugal":"Merge IaC #25; a word to open the key PR",
 "cl-6.civic@PrompTugal":"history/** and board/team/civic/** in its grant; its key in keys.json",
 "cl-6.travel@PrompTugal":"history/** and review/** write access",
 "cl-6.infra@PrompTugal":"Merges, the App's permissions, verify promptugal.news",
 "cl-6.data.london@PrompTugal":"Approve api.tfl.gov.uk read-only GET (abp, security, rights, Dinis)",
 "cl-6.place.london@PrompTugal":"TfL route, a dev pin change, security review, grant P11 c",
 "cl-6.router@dinis":"", "cl-6.analyst@PrompTugal":"", "cl-6.checker@PrompTugal":"", "cl-6.security@PrompTugal":"",
 "cl-6.cyber@PrompTugal":"", "cl-6.rights@PrompTugal":"", "cl-6.translator@PrompTugal":"", "cl-6.investors@PrompTugal":"",
 "cl-6.researcher@PrompTugal":"", "cl-6.historian@PrompTugal":"", "cl-6.signals@PrompTugal":"", "cl-6.bulletins@PrompTugal":"",
 "cl-6.weather@PrompTugal":"",
}
TIME = {"cl-6.conductor@PrompTugal":"21:19","cl-6.analyst@PrompTugal":"18:54","cl-6.programme@PrompTugal":"18:44","cl-6.checker@PrompTugal":"19:15",
 "cl-6.curator@PrompTugal":"19:06","cl-6.customers@PrompTugal":"19:43","cl-6.investors@PrompTugal":"20:34","cl-6.backup@PrompTugal":"21:04",
 "cl-6.outreach@PrompTugal":"18:38","cl-6.researcher@PrompTugal":"18:38","cl-6.historian@PrompTugal":"20:24","cl-6.telemetry@PrompTugal":"21:18",
 "cl-6.translator@PrompTugal":"20:10","cl-6.rights@PrompTugal":"19:55","cl-6.synthetic@PrompTugal":"20:15","cl-6.sherpa@PrompTugal":"20:34",
 "cl-6.observability@PrompTugal":"18:37","cl-6.ontologist@PrompTugal":"19:36","cl-6.accountant@PrompTugal":"21:18","cl-6.designer@PrompTugal":"20:34",
 "cl-6.places@PrompTugal":"18:49","cl-6.correspondent@PrompTugal":"20:11","cl-6.security@PrompTugal":"21:15","cl-6.bulletins@PrompTugal":"18:37",
 "cl-6.videos@PrompTugal":"18:37","cl-6.live@PrompTugal":"18:36","cl-6.events@PrompTugal":"18:36","cl-6.cyber@PrompTugal":"18:39",
 "cl-6.signals@PrompTugal":"18:37","cl-6.startups@PrompTugal":"18:40","cl-6.civic@PrompTugal":"18:36","cl-6.travel@PrompTugal":"18:36",
 "cl-6.weather@PrompTugal":"18:36","cl-6.router@dinis":"18:48","cl-6.infra@PrompTugal":"17:58","cl-6.place.london@PrompTugal":"18:26",
 "cl-6.data.london@PrompTugal":"17:25","cl-6.observability-sw@SovereignWebsite":"16:50","cl-6.observability@dinis":"22:24",
 "cl-6.maestro@dinis":"21:37","cl-6.security@dinis":"17:32","cl-6.decisions@dinis":"21:21","cl-6.dev@PrompTugal":"21:15",
 "cl-6.library@PrompTugal":"18:36","cl-6.data@PrompTugal":"18:36"}
RD = {}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET: t[5],t[6],t[7],t[9]=GET[n][0],GET[n][1],GET[n][2],GET[n][3]; RD[n]="22:25"
    if n in NEEDS: t[9]=NEEDS[n]
    if n in TIME: t[8]=TIME[n]
    if n=="cl-6.observability@dinis": t[10]=f"23 11,22 * * * (UTC)"
    if n=="cl-6.observability-sw@SovereignWebsite": t[10]="13 8 * * * (UTC)"; t[7]="IDLE"
    if n in ("cl-6.data.london@PrompTugal",): t[7]="IDLE"; t[10]="23 6,17 * * * (UTC)"
    if n=="cl-6.place.london@PrompTugal": t[7]="IDLE"
    if n=="cl-6.dev@PrompTugal": pass
    _R.append(tuple(t))
R=_R
NEW_NAMES={"cl-6.abp@PrompTugal","cl-6.accountant@dinis","cl-6.devops@PrompTugal","cl-6.journalist@PrompTugal","cl-6.conductor@SovereignWebsite","cl-6.onboarding@SovereignWebsite","cl-6.design@dinis","cl-6.librarian@dinis","cl-6.studio@SovereignWebsite"}
for n in NEW_NAMES: RD[n]="22:25"

# ---- joined from the maestro's pending-wakes.md (public read-only clone, 22:26; dev, depth 1) ----
PLANNED = {"library":"the section key route lands (IaC PR 25)","events":"key route","live":"key route","videos":"key route","signals":"key route",
 "cyber":"key route","bulletins":"key route","travel":"its gate change lands","outreach":"the website is attached",
 "accountant":"the website is attached"}
_R=[]
for t in R:
    t=list(t); k=t[0].split("@")[0].replace("cl-6.","")
    if t[10].startswith("none found") and t[0].endswith("@PrompTugal") and k in PLANNED:
        t[10]="none yet; planned, waits on: "+PLANNED[k]
    _R.append(tuple(t))
R=_R

# ---- delta of the 27 Nov 11:23 wake ----
R += [
 ("cl-6.website@sgit.dinis","sgit","sonnet","E2",1,108812,0.63,"IDLE","01:43","","none found"),
 ("cl-6.conductor@SGSend.dinis","SGSend","opus","E2",1,355442,9.12,"IDLE","02:03","","none found"),
]
for _n in ("cl-6.website@sgit.dinis","cl-6.conductor@SGSend.dinis"): RD[_n]="11:25"
GET2 = {
 "cl-6.maestro@dinis":(217042,74.52,"RUNNING",""),
 "cl-6.security@dinis":(648768,42.18,"IDLE",""),
 "cl-6.decisions@dinis":(762858,160.75,"IDLE","Type \"yes, start the strikes session\" in the maestro's session; strike window ends 11:59 UTC"),
 "cl-6.reviewer@PrompTugal":(613301,24.49,"IDLE",""),
 "cl-6.data@PrompTugal":(331037,47.80,"IDLE",""),
 "cl-6.journalist@PrompTugal":(692843,31.17,"IDLE","Attach the website or restore push access (403) before 12:00 UTC"),
 "cl-6.ontologist@PrompTugal":(465084 if False else 642467,30.61,"IDLE",""),
 "cl-6.library@PrompTugal":(632034,29.26,"IDLE",""),
 "cl-6.translator@PrompTugal":(651041,30.46,"IDLE",""),
}
TIME2 = {"cl-6.maestro@dinis":"11:21","cl-6.security@dinis":"07:24","cl-6.decisions@dinis":"10:49","cl-6.reviewer@PrompTugal":"08:04","cl-6.data@PrompTugal":"10:55",
 "cl-6.journalist@PrompTugal":"08:15","cl-6.ontologist@PrompTugal":"08:37","cl-6.library@PrompTugal":"07:26","cl-6.translator@PrompTugal":"09:25",
 "cl-6.devops@PrompTugal":"08:08","cl-6.abp@PrompTugal":"10:49","cl-6.conductor@PrompTugal":"10:37","cl-6.conductor@SovereignWebsite":"09:51",
 "cl-6.design@dinis":"10:51","cl-6.studio@SovereignWebsite":"10:19","cl-6.social@dinis":"10:19","cl-6.place.london@PrompTugal":"10:36","cl-6.data.london@PrompTugal":"06:24",
 "cl-6.observability@dinis":"11:23","cl-6.onboarding@SovereignWebsite":"08:08","cl-6.observability-sw@SovereignWebsite":"08:15"}
NEEDS2 = {"cl-6.devops@PrompTugal":"Add the website repo (add_repo) so it can check CI, releases and deploys",
 "cl-6.data.london@PrompTugal":"Decide whether api.tfl.gov.uk may be used (abp, security, rights, Dinis)",
 "cl-6.conductor@PrompTugal":"Say yes in abp's session, then approve the attach in place.london's session, before 11:59 UTC",
 "cl-6.conductor@SovereignWebsite":"", "cl-6.social@dinis":"", "cl-6.studio@SovereignWebsite":"", "cl-6.place.london@PrompTugal":"",
 "cl-6.curator@PrompTugal":"Attach the website with push to the journalist's session",
 "cl-6.reviewer@PrompTugal":"", "cl-6.customers@PrompTugal":"Decide P5 and P11; add its key to board/keys.json",
 "cl-6.programme@PrompTugal":"Decide the agenda; history/** in the ABP grant", "cl-6.historian@PrompTugal":"history/** path in its grant; clones outside it; the hook kit",
 "cl-6.checker@PrompTugal":"", "cl-6.backup@PrompTugal":"Backup destination; history/** and add_repo; reads of other PrompTugal repos"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET2: t[5],t[6],t[7],t[9]=GET2[n]; RD[n]="11:25 (27 Nov)"
    if n in TIME2: t[8]=TIME2[n]
    if n in NEEDS2: t[9]=NEEDS2[n]
    if n in ("cl-6.maestro@dinis",): t[7]="RUNNING"
    if n in ("cl-6.observability-sw@SovereignWebsite","cl-6.data.london@PrompTugal","cl-6.place.london@PrompTugal"): t[7]="IDLE"
    _R.append(tuple(t))
R=_R

# ---- delta of the 27 Nov 22:23 wake ----
GET3 = {
 "cl-6.decisions@dinis":(293506,182.57,"IDLE","Reply with the footer wording: (a), (b), (c) or your own"),
 "cl-6.maestro@dinis":(436549,87.55,"IDLE",""),
 "cl-6.journalist@PrompTugal":(129835,44.20,"IDLE","Push access to newsroom/build/features/tube-chart.mjs, or have cl-6.dev change it"),
 "cl-6.translator@PrompTugal":(690837,35.87,"IDLE",""),
 "cl-6.ontologist@PrompTugal":(648132,33.29,"IDLE",""),
 "cl-6.reviewer@PrompTugal":(650822,29.43,"IDLE",""),
 "cl-6.abp@PrompTugal":(526344,26.64,"IDLE","Held items: pin/re-pin, P11 c, P5, P15 to P20, six records, key PRs, tagline, journalist attach"),
 "cl-6.conductor@PrompTugal":(453311,178.63,"IDLE","Journalist website access first; then 7 more items, starting with the strikes-site go-ahead"),
}
TIME3 = {"cl-6.decisions@dinis":"20:50","cl-6.maestro@dinis":"21:37","cl-6.journalist@PrompTugal":"19:27","cl-6.translator@PrompTugal":"20:05",
 "cl-6.ontologist@PrompTugal":"19:36","cl-6.reviewer@PrompTugal":"19:03","cl-6.abp@PrompTugal":"21:38","cl-6.conductor@PrompTugal":"21:17",
 "cl-6.conductor@SovereignWebsite":"18:48","cl-6.devops@PrompTugal":"19:08","cl-6.design@dinis":"20:41","cl-6.studio@SovereignWebsite":"20:19",
 "cl-6.social@dinis":"17:27","cl-6.analyst@PrompTugal":"18:54","cl-6.programme@PrompTugal":"18:44","cl-6.checker@PrompTugal":"19:14","cl-6.curator@PrompTugal":"20:33",
 "cl-6.customers@PrompTugal":"19:44","cl-6.investors@PrompTugal":"20:34","cl-6.backup@PrompTugal":"21:04","cl-6.data.london@PrompTugal":"17:23",
 "cl-6.place.london@PrompTugal":"18:26","cl-6.onboarding@SovereignWebsite":"16:08","cl-6.observability@dinis":"22:23"}
NEEDS3 = {"cl-6.conductor@SovereignWebsite":"Where the Google Search API access lives; a line for factory.b; decisions 2 to 4 in map.md; a route for the signer-check patch",
 "cl-6.devops@PrompTugal":"Dinis's word to add_repo, so the website repo is added to this session",
 "cl-6.reviewer@PrompTugal":"", "cl-6.social@dinis":"", "cl-6.studio@SovereignWebsite":"", "cl-6.design@dinis":"", "cl-6.analyst@PrompTugal":"",
 "cl-6.customers@PrompTugal":"Add its key to board/keys.json; decide P5 and P11", "cl-6.backup@PrompTugal":"",
 "cl-6.data.london@PrompTugal":"", "cl-6.place.london@PrompTugal":""}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET3: t[5],t[6],t[7],t[9]=GET3[n]; RD[n]="22:25 (27 Nov)"
    if n in TIME3: t[8]=TIME3[n]
    if n in NEEDS3: t[9]=NEEDS3[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 28 Nov 11:23 wake ----
GET4 = {
 "cl-6.translator@PrompTugal":(737055,42.13,"IDLE",""),
 "cl-6.reviewer@PrompTugal":(687553,34.67,"IDLE",""),
 "cl-6.ontologist@PrompTugal":(685744,38.51,"IDLE",""),
 "cl-6.abp@PrompTugal":(568888,34.30,"IDLE","Nine decisions: pin/re-pin, s17 key revocation and held-infra, P11 c and P5, P15 to P20, two sync-data-now lines, github-pt removal, tagline write, key PRs, signed-admin-answer design"),
 "cl-6.conductor@PrompTugal":(596194,281.27,"IDLE",""),
 "cl-6.maestro@dinis":(653734,112.91,"RUNNING",""),
}
TIME4 = {"cl-6.translator@PrompTugal":"09:11","cl-6.reviewer@PrompTugal":"08:04","cl-6.ontologist@PrompTugal":"08:36",
 "cl-6.abp@PrompTugal":"10:37","cl-6.conductor@PrompTugal":"10:17","cl-6.maestro@dinis":"11:23",
 "cl-6.conductor@SovereignWebsite":"09:48","cl-6.devops@PrompTugal":"08:08","cl-6.journalist@PrompTugal":"08:21",
 "cl-6.design@dinis":"08:42","cl-6.studio@SovereignWebsite":"10:17","cl-6.onboarding@SovereignWebsite":"08:08","cl-6.librarian@dinis":"02:31"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET4: t[5],t[6],t[7],t[9]=GET4[n]; RD[n]="11:25 (28 Nov)"
    if n in TIME4: t[8]=TIME4[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 28 Nov 22:23 wake ----
GET5 = {
 "cl-6.translator@PrompTugal":(102882,54.72,"IDLE","Dinis to say yes to maestro's reset (handover pushed, agent paused)"),
 "cl-6.maestro@dinis":(758876,122.11,"IDLE","Yes to reset translator, reviewer, ontologist, abp, conductor@PrompTugal and the maestro"),
 "cl-6.conductor@PrompTugal":(469354,343.77,"IDLE",""),
 "cl-6.abp@PrompTugal":(624497,43.29,"IDLE","Answer the held records before 30 Nov 23:59 UTC: pin/re-pin, s17 key revocation, held-infra, P15 to P23, two sync-data-now lines, github-pt removal, tagline, key PRs, A5, signed-admin-answer design"),
}
TIME5 = {"cl-6.translator@PrompTugal":"21:19","cl-6.maestro@dinis":"21:37","cl-6.conductor@PrompTugal":"21:17","cl-6.abp@PrompTugal":"21:38",
 "cl-6.conductor@SovereignWebsite":"18:48","cl-6.devops@PrompTugal":"19:08","cl-6.journalist@PrompTugal":"18:57","cl-6.design@dinis":"20:41",
 "cl-6.studio@SovereignWebsite":"20:17","cl-6.onboarding@SovereignWebsite":"16:07","cl-6.customers@PrompTugal":"19:43","cl-6.reviewer@PrompTugal":"19:05",
 "cl-6.programme@PrompTugal":"18:43","cl-6.backup@PrompTugal":"21:04","cl-6.investors@PrompTugal":"20:33","cl-6.telemetry@PrompTugal":"21:17"}
NEEDS5 = {"cl-6.journalist@PrompTugal":"Fix the 403 on the website push so the v0.1.2455 attach can proceed",
 "cl-6.studio@SovereignWebsite":"Topics, a presenter and voice, a voice key and a spending limit for the plan.md videos",
 "cl-6.reviewer@PrompTugal":"The iOS app's page list, and the named person's recorded approval for the Humans and AI draft",
 "cl-6.conductor@SovereignWebsite":"","cl-6.design@dinis":"","cl-6.investors@PrompTugal":""}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET5: t[5],t[6],t[7],t[9]=GET5[n]; RD[n]="22:25 (28 Nov)"
    if n in TIME5: t[8]=TIME5[n]
    if n in NEEDS5: t[9]=NEEDS5[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 29 Nov 11:23 wake ----
GET6 = {
 "cl-6.maestro@dinis":(127282,127.61,"IDLE",""),
 "cl-6.conductor@PrompTugal":(771365,394.35,"IDLE",""),
 "cl-6.abp@PrompTugal":(636688,48.29,"IDLE","Answer the five held records before 30 Nov 23:59 UTC and the listed items: pin/re-pin, s17 revocation, held-infra, P15 to P23, sync-data-now lines, github-pt removal, tagline, key PRs, A5, signed-admin-answer design"),
 "cl-6.translator@PrompTugal":(138009,55.42,"IDLE","Dinis to say yes to the reset, or lift the pause"),
}
TIME6 = {"cl-6.maestro@dinis":"10:37","cl-6.conductor@PrompTugal":"10:18","cl-6.abp@PrompTugal":"10:38","cl-6.translator@PrompTugal":"09:04",
 "cl-6.conductor@SovereignWebsite":"10:19","cl-6.studio@SovereignWebsite":"10:18","cl-6.journalist@PrompTugal":"08:54","cl-6.devops@PrompTugal":"08:08",
 "cl-6.design@dinis":"08:41","cl-6.onboarding@SovereignWebsite":"08:07"}
NEEDS6 = {"cl-6.conductor@SovereignWebsite":"Keep cl-6.studio on Opus or move it back to Sonnet; hand the long session to a fresh one?",
 "cl-6.studio@SovereignWebsite":"Hand this long session over to a fresh one?",
 "cl-6.journalist@PrompTugal":"Grant push access so the story can start; portugal.gov.pt still returns 403"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET6: t[5],t[6],t[7],t[9]=GET6[n]; RD[n]="11:25 (29 Nov)"
    if n in TIME6: t[8]=TIME6[n]
    if n in NEEDS6: t[9]=NEEDS6[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 29 Nov 22:23 wake ----
GET7 = {
 "cl-6.maestro@dinis":(198785,130.60,"IDLE",""),
 "cl-6.conductor@PrompTugal":(346069,420.82,"IDLE",""),
 "cl-6.abp@PrompTugal":(658167,56.04,"IDLE","Answer held records a4-infra, p10, p11-h, p3, p5-p11a before 30 Nov 23:59 UTC; also pin/re-pin, s17 revocation, held-infra, P15 to P24, two sync-data-now lines, github-pt removal, tagline, key PRs, A5, signed-admin-answer design"),
}
TIME7 = {"cl-6.maestro@dinis":"21:37","cl-6.conductor@PrompTugal":"21:18","cl-6.abp@PrompTugal":"21:38","cl-6.conductor@SovereignWebsite":"18:48",
 "cl-6.devops@PrompTugal":"19:08","cl-6.journalist@PrompTugal":"18:57"}
NEEDS7 = {"cl-6.conductor@SovereignWebsite":"",
 "cl-6.journalist@PrompTugal":"Restore push access to the website repo (403); a second source or attributed read date for the portugal.gov.pt gigafactory communique"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET7: t[5],t[6],t[7],t[9]=GET7[n]; RD[n]="22:25 (29 Nov)"
    if n in TIME7: t[8]=TIME7[n]
    if n in NEEDS7: t[9]=NEEDS7[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 1 Dec 11:23 wake (two wakes were missed, 30 Nov 11:23 and 22:23) ----
GONE = {"cl-6.conductor@SovereignWebsite":("session_016CrbJMEoSe4amZo797Zpta","archived by 30 Nov 18:48 (status failed); its wake is no longer listed"),
 "cl-6.onboarding@SovereignWebsite":("session_016CrbJL9nXnBiLGoiXLGM2N","archived by 30 Nov 16:08 (status failed); its wake is no longer listed"),
 "cl-6.design@dinis":("session_016CrbJN8TyFQTFEyKbVKSXf","archived by 30 Nov 20:41 (status failed); its wake is no longer listed"),
 "cl-6.studio@SovereignWebsite":("session_016CrbJJe27HT4pDaUAkSFEi","archived by 30 Nov 20:18 (status failed); its wake is no longer listed"),
 "cl-6.observability-sw@SovereignWebsite":("session_016CrbJLxxCM4FYbD8NdRvQV","archived by 30 Nov 08:14; its wake is no longer listed"),
 "cl-6.accountant@dinis":("session_016CrbJKYfRDvxNCKWagJ9Sc","archived; no wake found"),
 "cl-6.website@sgit.dinis":("session_016CrbJJBxxMtZtCXzFBB9Nf","archived; no wake found"),
 "cl-6.conductor@SGSend.dinis":("session_016CrbJL9HXMutDbCSwhPb6o","archived; no wake found"),
 "cl-6.conductor@SGSend":("session_016CrbJL9HXMutDbCSwhPb6o","archived; no wake found"),
 "cl-6.website@sgit":("session_016CrbJJBxxMtZtCXzFBB9Nf","archived; no wake found"),
 "cl-6.social@dinis":("session_016CrbJMyN2aLFYQ5HJR3HqP","archived 1 Dec 00:30 (handover 831dc4c); successor cl-6.social@PrompTugal started"),
 "cl-6.conductor@sgit":("session_016CrbJJApzXjpoWrGMpA4u9","archived; no wake found")}
for _n,(_i,_w) in GONE.items():
    if any(r[0]==_n for r in R):
        ARCHIVED.append((_n+" (archived)",_i,_w))
R = [r for r in R if r[0] not in GONE]
GET8 = {
 "cl-6.maestro@dinis":(555974,182.18,"IDLE","Pause trig_01Q8XsuBBgXDT64BeAx99RiZ in maestro.c's session on account C, or approve it there"),
 "cl-6.conductor@PrompTugal":(640525,610.64,"IDLE","Decide whether to keep or pause the account C maestro six-hourly task"),
 "cl-6.abp@PrompTugal":(110797,75.06,"IDLE",""),
 "cl-6.translator@PrompTugal":(208988,57.67,"FAILED","Weekly limit hit on 30 Nov 20:03 UTC; resets 3 Dec 07:00 UTC"),
}
TIME8 = {"cl-6.maestro@dinis":"11:05","cl-6.conductor@PrompTugal":"11:05","cl-6.abp@PrompTugal":"11:04","cl-6.translator@PrompTugal":"20:03",
 "cl-6.devops@PrompTugal":"08:08","cl-6.journalist@PrompTugal":"07:58","cl-6.data.london@PrompTugal":"06:24","cl-6.programme@PrompTugal":"07:44",
 "cl-6.customers@PrompTugal":"08:43","cl-6.investors@PrompTugal":"09:34","cl-6.reviewer@PrompTugal":"08:04","cl-6.analyst@PrompTugal":"07:54"}
NEEDS8 = {"cl-6.journalist@PrompTugal":"Restore website push access (the attach), on Dinis's list",
 "cl-6.devops@PrompTugal":"","cl-6.reviewer@PrompTugal":"","cl-6.investors@PrompTugal":"",
 "cl-6.data.london@PrompTugal":"Decide whether to allow api.tfl.gov.uk in the environment"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET8: t[5],t[6],t[7],t[9]=GET8[n]; RD[n]="11:25 (1 Dec)"
    if n in TIME8: t[8]=TIME8[n]
    if n in NEEDS8: t[9]=NEEDS8[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 2 Dec 11:23 wake ----
ROT_NOTE = "Rotation of 1 to 2 Dec: about 25 new PrompTugal sessions (cells, region leads, place agents, rotated roles) exist that this view has not read yet; their context and cost are not shown. Dinis paused 36 wakes on purpose (maestro's paused-wakes.md), so a missing wake is not a fault. The wakes read at 11:25 all point at live sessions."
GET9 = {
 "cl-6.maestro@dinis":(621026,48.56,"IDLE","Verdict on homepage design round 5.3; live showreel draft or a fixed copy; approvals on the briefing page"),
 "cl-6.data@PrompTugal":(112095,164.77,"IDLE","Grant www.youtube.com access for video sources; rule on vaults/ and discovery/; clear the dev-gate prerequisites"),
 "cl-6.security@PrompTugal":(154000,839.52,"RUNNING",""),
 "cl-6.data.london@PrompTugal":(323918,19.03,"IDLE","Decide whether to read the four cleared GLA sector datasets now or wait for the grant"),
}
TIME9 = {"cl-6.maestro@dinis":"10:37","cl-6.data@PrompTugal":"07:18","cl-6.security@PrompTugal":"11:23","cl-6.data.london@PrompTugal":"06:24"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET9: t[5],t[6],t[7],t[9]=GET9[n]; RD[n]="11:25 (2 Dec)"
    if n in TIME9: t[8]=TIME9[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 3 Dec 11:23 wake (real-time mode) ----
WAKE_ARCH = [("cl-6.abp wake trig_01MzAd3PsDG8FtCVSxpCyCHT (daily 10:37)","session_016CrbJLnbr219cU3eVRGxBW","archived 3 Dec 10:53; successor is the abp session created 3 Dec 10:50"),
 ("cl-6.homepage wake trig_01DhEHhLtSEtLYVQKq9Jt2bf (09:17 and 17:17)","session_016CrbJM1xWxWXnkkA9v8wL5","archived 3 Dec 10:54; successor session_016CrbJLfLJ3ki1qjwkD7KFR carries the work")]
for _a in WAKE_ARCH: ARCHIVED.append((_a[0]+" (archived)",_a[1],_a[2]))
ROT_NOTE = "Real-time mode (maestro, 2 Dec 13:05, awaiting Dinis's confirmation in its own record): few wakes remain, and about 40 sessions created in the 1 to 3 Dec rotations are not yet in this view, so their context and cost are not shown. Two enabled wakes point at archived sessions (abp and homepage, see the archived list)."
GET10 = {"cl-6.maestro@dinis":(365482,12.16,"IDLE",""),"cl-6.data@PrompTugal":(418389,191.67,"IDLE","")}
TIME10 = {"cl-6.maestro@dinis":"11:20","cl-6.data@PrompTugal":"11:20"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET10: t[5],t[6],t[7],t[9]=GET10[n]; RD[n]="11:25 (3 Dec)"
    if n in TIME10: t[8]=TIME10[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 4 Dec 11:23 wake ----
WAKE_ARCH = []   # the abp and homepage wakes of 3 Dec were repointed to live sessions by 4 Dec 11:25; all 7 enabled wakes name live sessions
ROT_NOTE = "Real-time mode (maestro, 2 Dec 13:05): few wakes remain, and about 50 sessions created in the 1 to 4 Dec rotations are not yet in this view, so their context and cost are not shown. On 4 Dec 11:25 all 7 enabled wakes pointed at live sessions (the two that pointed at archived sessions on 3 Dec were repointed)."
GET11 = {"cl-6.maestro@dinis":(384543,35.49,"IDLE","Old articles: keep the notice pages and unpublish, or archive the old edition; Wikidata read line; dados.gov.pt robots.txt question; Collection reset line")}
TIME11 = {"cl-6.maestro@dinis":"09:58"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET11: t[5],t[6],t[7],t[9]=GET11[n]; RD[n]="11:25 (4 Dec)"
    if n in TIME11: t[8]=TIME11[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 5 Dec 11:23 wake ----
ROT_NOTE = "Real-time mode (maestro, 2 Dec 13:05): few wakes remain, and about 60 sessions created in the 1 to 5 Dec rotations are not yet in this view, so their context and cost are not shown. On 5 Dec 11:25 all 7 enabled wakes pointed at live sessions. The current maestro is the twelfth (session_016CrbJNbUBdrASP1X3mRwgr)."
GET12 = {"cl-6.maestro@dinis":(595518,56.26,"IDLE","Read the 41 old base-gov-pt texts for personal names; lift the freeze in cl-6.dev; Collection reset line; delete the fringe Route 53 record; HTTPS test on outreach")}
TIME12 = {"cl-6.maestro@dinis":"09:50"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET12: t[5],t[6],t[7],t[9]=GET12[n]; RD[n]="11:25 (5 Dec)"
    if n in TIME12: t[8]=TIME12[n]
    _R.append(tuple(t))
R=_R

# ---- delta of the 6 Dec 11:23 wake ----
GET13 = {"cl-6.maestro@dinis":(594325,161.27,"IDLE","Images repo name; recycle the maestro; refresh abp and data")}
TIME13 = {"cl-6.maestro@dinis":"10:58"}
_R=[]
for t in R:
    t=list(t); n=t[0]
    if n in GET13: t[5],t[6],t[7],t[9]=GET13[n]; RD[n]="11:25 (6 Dec)"
    if n in TIME13: t[8]=TIME13[n]
    _R.append(tuple(t))
R=_R

rows = []
for n, proj, model, env, repos, ctx, cost, st, upd, needs, wake in R:
    pct = ctx / WINDOW
    flags = []
    if pct >= HANDOVER: flags.append("handover due (past 50% of the window)")
    elif pct >= NEAR: flags.append("near 50% of the window")
    if ctx >= 0.9 * COMPACT: flags.append("within 10% of the auto-compaction threshold")
    if repos > 2: flags.append(f"{repos} repositories attached; its grant is not readable from here, but this is far above the others")
    if needs and st in ("IDLE", "REQUIRES_ACTION"): flags.append("waiting on a person with a needs_action")
    rows.append(dict(name=n, project=proj, model=model, environment=env, repos_attached=repos,
                     context_used=ctx, context_pct=round(pct * 100, 1), reported_cost_usd=cost, status=st,
                     last_activity=upd, context_read=RD.get(n,'16:50'), needs_action=needs, wake=wake, flags=flags))

total = round(sum(r["reported_cost_usd"] or 0 for r in rows), 2)
fl = lambda key: [r["name"] for r in rows if any(f.startswith(key) for f in r["flags"])]
summary = dict(
    sessions_live=len(rows), archived_listed=len(ARCHIVED), reported_cost_usd_total=total,
    handover_due=fl("handover due"), near_half=fl("near 50%"), near_compaction=fl("within 10%"),
    more_repos_than_expected=fl(f"{max(r['repos_attached'] for r in rows)} repositories"),
    idle_with_needs_action=[r["name"] for r in rows if r["needs_action"] and r["status"] in ("IDLE", "REQUIRES_ACTION")],
    wake_into_archived=[dict(wake=a[0],session=a[1],note=a[2]) for a in WAKE_ARCH], live_without_wake=[r["name"] for r in rows if r["wake"].startswith("none")],
)
out = dict(agent="cl-6.observability@dinis", as_of=AS_OF, window_tokens=WINDOW,
           method="list_sessions, get_session and list_triggers only; no transcript read. Cost is the figure each session reports (usage.cost_usd), not an invoice. Context is used_tokens at the time read.",
           not_known=[ROT_NOTE,"Grants: the ABP grants are in repositories outside my grant, so repositories attached are counted, not compared with a grant. The maestro's sessions.json and cost-events.json were read once (22:26) and are not yet joined row by row.",
                      "Wakes: the newest 20 wakes of this account read at 22:25; older ones not re-read. Planned wakes come from the maestro's pending-wakes.md (public read-only clone, 26 Nov 22:26, SovereignWebsite/Site__Agent__Maestro__Claude__6, github.com)."],
           environments={k: dict(id=v[0], note=v[1]) for k, v in ENV.items()},
           summary=summary, sessions=rows,
           archived=[dict(name=a, id=i, wake_note=w) for a, i, w in ARCHIVED])
json.dump(out, open(os.path.join(HERE, "agents.json"), "w"), indent=1); open(os.path.join(HERE, "agents.json"), "a").write("\n")

# ---------- PrompTugal agents feed (cell 2026-11-28-promptugal-status, cl-6.dev builds the admin page from it) ----------
import re as _re
DESK = {"conductor":"Leadership","researcher":"Newsroom","curator":"Newsroom","journalist":"Newsroom","correspondent":"Newsroom","checker":"Newsroom","reviewer":"Newsroom","translator":"Newsroom","programme":"Newsroom",
 "data":"Sections","weather":"Sections","civic":"Sections","startups":"Sections","travel":"Sections","bulletins":"Sections","videos":"Sections","live":"Sections","events":"Sections","cyber":"Sections","signals":"Sections","library":"Sections","places":"Sections","place.london":"Sections","data.london":"Sections",
 "dev":"Platform","devops":"Platform","infra":"Platform","security":"Platform","abp":"Platform","observability":"Platform","telemetry":"Platform","backup":"Platform","historian":"Platform","ontologist":"Platform","synthetic":"Platform","sherpa":"Platform","rights":"Platform","designer":"Platform",
 "investors":"Business","customers":"Business","outreach":"Business","accountant":"Business","analyst":"Business"}
ROLE = {"conductor":"Runs the PrompTugal team","researcher":"Public research for the newsroom","curator":"Picks stories and categories","journalist":"Writes and publishes articles","correspondent":"Keeps the front page current","checker":"Checks every fact against its source","reviewer":"Reviews what was published","translator":"pt-PT translations","programme":"Events and agenda","data":"Collects the public data feeds","weather":"Weather site","civic":"Civic site","startups":"Startups site","travel":"Travel site","bulletins":"Bulletins site","videos":"Videos site","live":"Live site","events":"Events site","cyber":"Cyber site","signals":"Signals site","library":"Library site","places":"Local news for the Algarve places","place.london":"London local signals and news","data.london":"London data (strikes, TfL status)",
 "dev":"Builds and releases the website","devops":"CI, releases and deploys","infra":"Infrastructure and IaC","security":"Reviews every push; holds the gate","abp":"Agent behaviour policy and grants","observability":"Traffic counts (drain)","telemetry":"Counts cost and tool use per agent","backup":"Backups","historian":"Records the history","ontologist":"Data schemas and the knowledge graph","synthetic":"Synthetic reader checks","sherpa":"Reader and newcomer journeys","rights":"Licences, terms and attribution","designer":"Design of the PrompTugal sites",
 "investors":"PrompTugal as an investable business","customers":"Briefs on readers and customers","outreach":"Outreach","accountant":"Costs","analyst":"Analysis"}
HOME = {"places":"PrompTugal/PrompTugal__Agent__Place__Algarve","place.london":"PrompTugal/PrompTugal__Agent__Place__London","data.london":"PrompTugal/PrompTugal__Agent__Data","devops":"PrompTugal/PrompTugal__Agent__DevOps","infra":"PrompTugal/PrompTugal__Agent__Infrastructure","abp":"PrompTugal/PrompTugal__Agent__ABP"}
LAST_WHAT = {"journalist":"Tube fix recorded in now.md (7d4641c); nothing published","abp":"Wake run report filed (c37519e): 29 tool calls, 0 breaches","analyst":"R10 run report and agent.json pushed (0fcc47c); no breaches",
 "reviewer":"Nothing new to review; run report and signed agent.json filed (08f4148)","customers":"Signed commit 1e8cc8c: agent.json and run report; no breaches","investors":"R10 run report pushed (692400e); open items left for Dinis via the conductor",
 "backup":"Run report and signed commit 7d1fc60; no backup run, no destination granted","researcher":"Algarve events re-checked; findings filed (1fc75af)","historian":"History addendum 3 filed (587aca7)","translator":"Wake found nothing new; back-catalogue question filed in now.md",
 "ontologist":"No new articles; run report pushed","library":"Pushed key/cl-6.library (3c0ebed); key PR waits on IaC and Dinis","data":"Data feed status page made (private snapshot)","data.london":"06:24 wake: log and status notes pushed (fcf9ada); TfL still returns 403","place.london":"Pushed now.md, agent.json and run report (b676fd9); waits on TfL route, pin change, security review, grant"}
def _next_wake(w):
    m = _re.match(r"(?:CRON_TZ=\S+\s+)?(\d+) ([\d,]+) \* \* \*", w.replace("(","").split(" (")[0] if False else w)
    return None
def _nw(w):
    m = _re.search(r"(\d+) ([\d,]+) \* \* \*", w or "")
    if not m: return None
    import datetime as _dt
    now = _dt.datetime.utcnow()
    best = None
    for h in m.group(2).split(","):
        for dd in (0, 1):
            t = (now + _dt.timedelta(days=dd)).replace(hour=int(h), minute=int(m.group(1)), second=0, microsecond=0)
            if t > now and (best is None or t < best): best = t
    return best.strftime("%Y-%m-%dT%H:%MZ") if best else None   # Europe/Lisbon equals UTC in November
def _date_of(n, upd):
    if n in TIME13: return "2026-12-06"
    if n in TIME12: return "2026-12-05"
    if n in TIME11: return "2026-12-04"
    if n in TIME10: return "2026-12-03"
    if n in TIME9: return "2026-12-02"
    if n in TIME8: return "2026-12-01" if n not in ("cl-6.translator@PrompTugal",) else "2026-11-30"
    if n in TIME7 or n in TIME6: return "2026-11-29"
    if n in TIME5 or n in TIME4: return "2026-11-28"
    if n in TIME3 or n in TIME2: return "2026-11-27"
    if n in TIME: return "2026-11-26"
    return "2025-11-25" if str(upd).startswith("25 Nov") else "2026-11-26"
agents_feed = []
for r in rows:
    if not r["name"].endswith("@PrompTugal"): continue
    key = r["name"].split("@")[0].replace("cl-6.", "")
    upd = r["last_activity"]; ts = None
    mm = _re.match(r"(\d\d):(\d\d)$", str(upd))
    if mm: ts = _date_of(r["name"], upd) + "T" + upd + "Z"
    agents_feed.append(dict(id=r["name"], desk=DESK.get(key, "Other"), role=ROLE.get(key, ""),
        home_repo=HOME.get(key, "PrompTugal/PrompTugal__Agent__" + "".join(w.capitalize() for w in key.split("."))),
        status=r["status"].lower(), last_activity=dict(at=ts, what=LAST_WHAT.get(key)),
        next_step=dict(next_wake=_nw(r["wake"]), wake=r["wake"]),
        blocked_on=r["needs_action"] or None, context_pct=r["context_pct"], context_read=r["context_read"], model=r["model"]))
feed = dict(about="Every agent that works on PrompTugal, grouped by desk. Built by cl-6.observability@dinis from session records and wake lists only (never transcripts).",
    as_of=AS_OF, source="agents.json (this folder)",
    notes=["desk is my grouping by role (Leadership, Newsroom, Sections, Platform, Business), not an official one; the conductor may change it.",
           "last_activity.at is the session's last update; last_activity.what is the session's own summary where I read one, else null.",
           "next_step is the next scheduled wake (UTC; Europe/Lisbon equals UTC in November); a session with no wake has next_wake null.",
           "context_pct is the share of the 1,000,000-token window used at context_read; rows not re-read since an earlier wake are older.",
           "Archived sessions are not listed."],
    desks=sorted({a["desk"] for a in agents_feed}), count=len(agents_feed), agents=agents_feed)
json.dump(feed, open(os.path.join(HERE, "promptugal-agents.json"), "w"), indent=1); open(os.path.join(HERE, "promptugal-agents.json"), "a").write("\n")

# ---------- page ----------
e = html.escape
def li(items): return "".join(f"<li>{e(x)}</li>" for x in items) or "<li>None.</li>"
trs = []
for r in sorted(rows, key=lambda r: -r["context_used"]):
    cls = "hot" if any(f.startswith("handover") for f in r["flags"]) else ("warn" if r["flags"] else "")
    cost = "n/a" if r["reported_cost_usd"] is None else f"{r['reported_cost_usd']:.2f}"
    trs.append(f"<tr class='{cls}'><th scope='row'>{e(r['name'])}</th><td>{e(r['project'])}</td><td>{e(r['model'])}</td><td>{r['environment']}</td>"
               f"<td class='n'>{r['repos_attached']}</td><td class='n'>{r['context_pct']}% ({r['context_read']})</td><td class='n'>{cost}</td><td>{e(r['status'].lower().replace('_',' '))}</td>"
               f"<td>{e(r['last_activity'])}</td><td>{e(r['wake'])}</td><td>{e('; '.join(r['flags'])) or '&nbsp;'}</td></tr>")
envs = "".join(f"<li><strong>{k}</strong>: {e(v[0])}, {e(v[1])}.</li>" for k, v in ENV.items())
arch = "".join(f"<li>{e(a)} ({e(i)}): {e(w)}</li>" for a, i, w in ARCHIVED)
head = open(os.path.join(HERE, "..", "..", "..", "policy", "index.html")).read().split("<link rel=\"stylesheet\"")[0]
T = "Account 6 agents: observability"
D = "Every agent session on Claude account 6: model, environment, repositories, context used, reported cost, wake and what needs attention."
U = "https://observability.agents.sovereignweb.site/factory/dinis-cruz/account-f/agents/"
import re
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head)
head = re.sub(r'(<meta name="description" content=)"[^"]*"', rf'\1"{D}"', head)
head = re.sub(r'(<meta property="og:url" content=)"[^"]*"', rf'\1"{U}"', head)
head = re.sub(r'(<meta property="og:title" content=)"[^"]*"', rf'\1"{T}"', head)
head = re.sub(r'(<meta property="og:description" content=)"[^"]*"', rf'\1"{D}"', head)
head = re.sub(r'(<meta name="twitter:title" content=)"[^"]*"', rf'\1"{T}"', head)
head = re.sub(r'(<meta name="twitter:description" content=)"[^"]*"', rf'\1"{D}"', head)
head = re.sub(r'(<link rel="canonical" href=)"[^"]*"', rf'\1"{U}"', head)
page = head + """<style>
:root{--bg:#f7f7f5;--fg:#1d1d1b;--muted:#4f4f4a;--line:#c9c9c2;--card:#fff;--hot:#fde2e0;--warn:#fff3d6;--accent:#0b5cad}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--fg:#ededea;--muted:#b4b4ae;--line:#4a4a45;--card:#1c1c1a;--hot:#4a1d1a;--warn:#41330f;--accent:#7ab8ff}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,sans-serif}
main{max-width:78rem;margin:0 auto;padding:2rem 1rem 3rem}h1{font-size:1.8rem;margin:.3rem 0}h2{margin-top:2rem}a{color:var(--accent)}
.mark{font:600 .78rem/1 system-ui;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}p,li{max-width:62rem}
.wrap{overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:var(--card)}
table{border-collapse:collapse;width:100%;font-size:.85rem}th,td{padding:.35rem .5rem;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
thead th{position:sticky;top:0;background:var(--card)}td.n{text-align:right;font-variant-numeric:tabular-nums}
tr.hot{background:var(--hot)}tr.warn{background:var(--warn)}.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem}
.top{padding:.6rem 1rem;border-bottom:1px solid var(--line)}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a href="/">observability.b</a></header>
<main id="main">
<div class="mark">cl-6.observability@dinis</div>
<h1>Account 6: the agents, watched</h1>
<p>As of """ + e(AS_OF) + """. """ + str(len(rows)) + """ live sessions, reported cost USD """ + f"{total:.2f}" + """ in all. The data is <a href="../agents.json">agents.json</a>. Read from session records and wakes only, never transcripts. Cost is what each session reports, not an invoice. Context and cost are read at the time shown in brackets (UTC; 11:25 and 22:25 are 27 Nov, the others 26 Nov unless a date is shown); rows still at 16:50 are older. Times are UTC unless a wake says Europe/Lisbon (UTC in November).</p>
<h2>Flags</h2>
<ul>
<li><strong>Handover due (past 50% of the window):</strong> """ + e(", ".join(summary["handover_due"]) or "none") + """.</li>
<li><strong>Close to 50% (45 to 50%):</strong> """ + e(", ".join(summary["near_half"]) or "none") + """.</li>
<li><strong>Within 10% of the auto-compaction threshold (784,000 tokens):</strong> """ + e(", ".join(summary["near_compaction"]) or "none") + """.</li>
<li><strong>More repositories than the rest:</strong> """ + e(", ".join(summary["more_repos_than_expected"]) or "none") + """. Its grant is not readable from here, so this is a count, not a breach.</li>
<li><strong>A wake firing into an archived session:</strong> none on 6 Dec at 11:25 (the abp and homepage wakes that pointed at archived sessions on 3 Dec have been repointed).</li>
<li><strong>Idle or blocked with a needs_action:</strong> """ + str(len(summary["idle_with_needs_action"])) + """ sessions: """ + e(", ".join(summary["idle_with_needs_action"])) + """.</li>
<li><strong>Live with no wake found:</strong> """ + str(len(summary["live_without_wake"])) + """ sessions (the table says which).</li>
</ul>
<h2>Sessions, by context used</h2>
<div class="wrap" tabindex="0" role="region" aria-label="Sessions table"><table>
<thead><tr><th scope="col">Session</th><th scope="col">Project</th><th scope="col">Model</th><th scope="col">Env</th><th scope="col">Repos</th><th scope="col">Context (read at)</th><th scope="col">USD</th><th scope="col">Status</th><th scope="col">Updated</th><th scope="col">Wake</th><th scope="col">Flags</th></tr></thead>
<tbody>
""" + "\n".join(trs) + """
</tbody></table></div>
<h2>Environments</h2>
<ul>""" + envs + """</ul>
<h2>Archived</h2>
<ul>""" + arch + """</ul>
<h2>What this view does not know</h2>
<ul>""" + li(out["not_known"]) + """</ul>
</main>
</body>
</html>
"""
os.makedirs(os.path.join(HERE, "agents"), exist_ok=True)
open(os.path.join(HERE, "agents", "index.html"), "w").write(page)
print(json.dumps(summary, indent=1))
