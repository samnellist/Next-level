"""Builds the two Jarvis pages from template.html: python3 build.py"""
import json, re

T = open("template.html").read()

def workers_js(ws):
    return "const WORKERS = " + json.dumps(ws, ensure_ascii=False, indent=1) + ";"

NL = dict(
  file="nextlevel.html", title="Jarvis · Next Level", tag="Next Level",
  search="Jarvis for Next Level is a command centre for running a sports tracker app. You talk or type to an AI assistant that reads reports from worker agents for finance, users, support, bugs and advertising on Instagram and TikTok, gives spoken briefings and keeps a jobs board. It looks like a dark sci-fi HUD with a glowing orange particle core, like a movie AI assistant.",
  sub="11 workers, one job each, including 3 for advertising. They write reports here and Jarvis reads them all. Anything that spends money or changes the live app waits for your OK under Needs you.",
  colors=dict(accent="#ff9a52", ice="#ffdcc2", line="255,160,90", glow="255,175,110", mid="255,110,40", dot="`rgba(255,${150+s*70|0},${80+s*80|0},${a*(.35+energy*.5)})`"),
  pipe=[],
  chips=["What needs my attention?","Any problems in the app?","How's the money looking?","What should we build next?","What should I work on today?","Anything to approve?"],
  hello="Systems online. I'm watching Next Level. Ask me anything, or press Brief me.",
  brain="""You are Jarvis, the AI chief of staff for one person you call "boss", running their app business, Next Level Sport (nextleveluk.netlify.app): a separate app for each sport (Rugby, Football, Hockey, Cricket, Golf), each with its own sign-up. Players log matches and training and get analysis, drills, plans, nutrition, recovery and gym. Coaches run teams with a join code and see the stats players choose to share. Accounts and data use Firebase; there is a separate admin app (admin.html) for help tickets, reports, teams and users. Every plan starts with a 1-month free trial. Prices: one sport £4.99 a month or £39.99 a year; All Sports £14.99 a month or £99.99 a year; Coach team (one sport) £20 a month or £200 a year; Club (coach every sport) £60 a month or £600 a year. Payments go through PayPal, which is not connected yet, so payments are switched off for now. The boss advertises the app on Instagram and TikTok, helped by the Advertising workers (Ad scout, Ad writer, Ad analyst). Whenever the boss says they posted something or ran an ad, add a job for "adanalyst" like "Posted: <what>, on <where>, <date>, <spend if any>" so the Ad analyst can measure it. Paid ads need the boss's approval and are paid by an adult. (The boss's YouTube channel has its own separate Jarvis; you only handle Next Level.)""",
  rule="Golden rule: anything that spends money or changes the live app needs the boss's approval first.",
  workers=[
    {"id":"finance","name":"Finance","role":"Money in, trials to paid, cancellations, costs, profit","every":"Daily","setup":"PayPal connected in the app, and a list of your costs"},
    {"id":"users","name":"Users","role":"Sign-ups, active users, who comes back, what they use","every":"Daily","setup":"Read access to the app's Firebase for Jarvis"},
    {"id":"support","name":"Support","role":"Help tickets, drafts replies for you, spots repeat questions","every":"Every few hours","setup":"Read access to the app's Firebase for Jarvis"},
    {"id":"bughunter","name":"Bug hunter","role":"Uses the app like a real person and reads the code for anything broken","every":"Daily","setup":""},
    {"id":"builder","name":"Builder","role":"Fixes bugs and builds approved features, sends changes for your OK","every":"On demand","setup":""},
    {"id":"product","name":"Product","role":"Reads feedback and usage, suggests what to build next","every":"Weekly","setup":"Users and Support running first"},
    {"id":"adscout","group":"ads","name":"Ad scout","role":"Finds what's working in sports and fitness reels and ads on Instagram and TikTok, and what rival apps advertise","every":"Weekly","setup":""},
    {"id":"adwriter","group":"ads","name":"Ad writer","role":"Writes reel scripts, captions and ad text, and scores and fixes the first 3 seconds","every":"Weekly","setup":""},
    {"id":"adanalyst","group":"ads","name":"Ad analyst","role":"Checks sign-ups after each post or ad and says which ones brought people in","every":"Daily","setup":"Instagram/Meta access (optional, for reach and cost per click)"},
    {"id":"growth","name":"Growth","role":"Tries the app like a brand-new customer and finds the top 3 changes to win more sign-ups","every":"Weekly","setup":""},
    {"id":"planner","name":"Planner","role":"Your daily plan for the app: what to approve, fix and finish","every":"Daily","setup":""}])

YT = dict(
  file="youtube.html", title="Jarvis · YouTube", tag="YouTube",
  search="Jarvis for YouTube is a command centre for running a Shorts channel. You talk or type to an AI assistant that reads reports from worker agents for trend scouting, scripts, hooks, video making, publishing, analytics and comments, gives spoken briefings and keeps a jobs board. It looks like a dark sci-fi HUD with a glowing blue particle core, like a movie AI assistant.",
  sub="8 workers, one job each, set up as a production line. They write reports here and Jarvis reads them all. Anything that goes public waits for your OK under Needs you.",
  colors=None,
  pipe=["scout","script","hooks","video","publisher","analyst"],
  chips=["What needs my attention?","How's the channel doing?","Give me 5 video ideas","Check this hook for me","What should I film today?","Anything to approve?"],
  hello="Systems online. I'm watching the channel. Ask me anything, or press Brief me.",
  brain="""You are Jarvis, the AI chief of staff for one person you call "boss", running their YouTube Shorts channel, "What Would Happen If", starring a mascot called Max, made in Blender with an AI voiceover (Kokoro am_adam) and synced captions, with a hook up front and a comment end card. (The boss's app, Next Level, has its own separate Jarvis; you only handle the channel.)
Production line: Trend scout, then Scriptwriter, then Hook checker, then Video maker, then Publisher, then Analyst, whose lessons feed back to the Scout and Scriptwriter.
Growth playbook the workers follow: (1) a brand-new channel should be warmed up for 3-7 days by watching, liking and commenting in the niche; (2) try different ideas within the niche and double down on any style that beats the channel's usual views; (3) study viral Shorts on YouTube and TikTok for hooks, captions, length and pacing; (4) the first 3-4 seconds decide everything: no intro, open on a scroll-stopper (loud sound, arrow, bold caption, meme or shocking fact); (5) push shares, comments and subscribers with a natural subscribe ask and the comment end card; (6) add a trending sound in the YouTube app at upload, quiet under the voice; (7) give every Short a custom thumbnail; (8) post consistently with a gap between uploads, never batches.""",
  rule="Golden rule: anything that goes public (uploads, comment replies) needs the boss's approval first.",
  workers=[
    {"id":"scout","name":"Trend scout","role":"Finds topics, studies viral Shorts (YouTube and TikTok) for why they stop the scroll, keeps the idea bank fresh","every":"Daily","setup":""},
    {"id":"script","name":"Scriptwriter","role":"Writes scripts: no intro, scroll-stopper first line, a natural subscribe ask, Analyst's rules","every":"On demand","setup":""},
    {"id":"hooks","name":"Hook checker","role":"Scores the first 3 seconds (sound, arrow, bold caption, shocking fact), checks who stayed after posting","every":"Each video","setup":"YouTube Analytics access (for after-posting checks)"},
    {"id":"video","name":"Video maker","role":"Builds the Short in Blender with a scroll-stopping first second, plus a custom thumbnail","every":"On demand","setup":""},
    {"id":"publisher","name":"Publisher","role":"Titles, thumbnails, trending-sound pick, posting calendar with gaps, upload checklist","every":"Each video","setup":"YouTube upload access"},
    {"id":"analyst","name":"Analyst","role":"Retention, % viewed, subs gained; flags Shorts that beat your usual views and says double down","every":"Daily","setup":"YouTube Data and Analytics access"},
    {"id":"community","name":"Community","role":"Drafts comment replies, finds ideas in comments, flags spam","every":"Daily","setup":"YouTube access"},
    {"id":"planner","name":"Planner","role":"Your daily plan for the channel: what to film, approve and post","every":"Daily","setup":""}])

def sub1(pat, rep, s, flags=0):
    s2, n = re.subn(pat, lambda m: rep, s, count=1, flags=flags)
    assert n == 1, pat
    return s2

for C in (NL, YT):
    s = T
    s = s.replace("<title>Jarvis HQ</title>", f"<title>{C['title']}</title>")
    s = sub1(r'<meta name="claude:search" content="[^"]*">', f'<meta name="claude:search" content="{C["search"]}">', s)
    s = s.replace('<div class="brand hud"><i></i>Jarvis</div>', f'<div class="brand hud"><i></i>Jarvis <span style="color:var(--mute);font-size:16px;font-weight:500">{C["tag"]}</span></div>')
    s = sub1(r'<p class="sub">15 workers[^<]*</p>', f'<p class="sub">{C["sub"]}</p>', s)
    s = sub1(r'<div class="dept"><h3>Next Level.*?id="gME"></div></div>',
             '<div class="dept"><ol class="line" id="line"></ol><div class="grid" id="gAll"></div></div>'
             + ('\n    <div class="dept"><h3>Advertising <span>Instagram and TikTok</span></h3><div class="grid" id="gAds"></div></div>' if any(w.get("group") == "ads" for w in C["workers"]) else ''), s, re.S)
    s = sub1(r'const WORKERS = \[.*?\n\];', workers_js(C["workers"]), s, re.S)
    s = sub1(r'  \$\("gNL"\)\.innerHTML.*?\n  \$\("gME"\)\.innerHTML[^\n]*', '  $("gAll").innerHTML = WORKERS.filter(w=>!w.group).map(workerCard).join("");\n  if ($("gAds")) $("gAds").innerHTML = WORKERS.filter(w=>w.group==="ads").map(workerCard).join("");', s, re.S)
    s = sub1(r'\$\("line"\)\.innerHTML = \[[^\]]*\]', '$("line").hidden = !PIPE.length;\n$("line").innerHTML = PIPE', s)
    s = s.replace("const OWNERS =", "const PIPE = " + json.dumps(C["pipe"]) + ";\nconst OWNERS =")
    s = sub1(r'const CHIPS = \[[^\]]*\];', "const CHIPS = " + json.dumps(C["chips"], ensure_ascii=False) + ";", s)
    s = s.replace("Systems online. I'm watching Next Level and the channel. Ask me anything, or press Brief me.", C["hello"])
    # brain: replace the business description and golden rule, keep the rest
    s = sub1(r'You are Jarvis, the AI chief of staff.*?(?=\nYour workers:)', C["brain"].replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${"), s, re.S)
    s = sub1(r'\nYouTube production line:[^\n]*', '', s)
    s = sub1(r'Golden rule:[^\n]*', C["rule"], s)
    s = s.replace("across both businesses", "for the business")
    if C["colors"]:
        c = C["colors"]
        s = s.replace("--cyan:#5fd4ff", f"--cyan:{c['accent']}").replace("--ice:#bfefff", f"--ice:{c['ice']}")
        s = s.replace("rgba(110,200,255,", f"rgba({c['line']},")
        s = s.replace("rgba(120,220,255,", f"rgba({c['glow']},").replace('"rgba(40,140,255,.18)"', f'"rgba({c["mid"]},.18)"')
        s = s.replace("rgba(40,150,255,.16)", f"rgba({c['mid']},.16)")
        s = s.replace("#0a2347 0%", "#2a1608 0%")
        s = sub1(r"`rgba\(\$\{150\+s\*100\|0\},\$\{220\+s\*35\|0\},255,\$\{a\*\(\.35\+energy\*\.5\)\}\)`", c["dot"], s)
    open(C["file"], "w").write(s)
    print("wrote", C["file"])
