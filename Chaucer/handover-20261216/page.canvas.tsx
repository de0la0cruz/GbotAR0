import { Page, Section, Text, Table } from "grok/canvas";

type Block =
  | { type: "p"; text: string }
  | { type: "table"; rows: string[][] }
  | { type: "ul"; items: string[] }
  | { type: "ol"; items: string[] };

const DATA: { intro: string[]; sections: { h: string; blocks: Block[] }[] } = {
 "intro": [
  "Good morning, Edgar. Here's your handover for Wednesday, December 16, 2026, written on Tuesday evening, December 15. At 4:21 PM ET on Dec 15 you said \"stop all agents\", and Relay paused all of its own routines and told every lane to stop. The stop order was issued at 5:02 PM ET on Dec 15: stop everything except the main critical task (GitHub repo linking and making repos public). At 7:50 PM all 10 lanes were pinged urgently with \"stop on, be on idle, no further work needed as of right now\", and all 10 confirmed within seconds. Relay has 27 paused routines: 9 were active up to the stop and 18 were already dormant. All 10 lanes are idle."
 ],
 "sections": [
  {
   "h": "Relay's 27 paused routines",
   "blocks": [
    {
     "type": "p",
     "text": "Here is a list of all 27 routines that were paused and their details. 9 were active up to the stop, and 18 were already dormant."
    },
    {
     "type": "table",
     "rows": [
      [
       "#",
       "Routine",
       "What it does",
       "Schedule",
       "Last run",
       "Before the stop"
      ],
      [
       "1",
       "A0 10-sector unpark watcher",
       "Watched the A0 agent lane and kept the 10-sector \"unpark\" work moving (an August project)",
       "Every 5 min, weekdays 8 AM-11:55 PM",
       "Last run Aug 21, 4:43 PM (failed)",
       "Already dormant"
      ],
      [
       "2",
       "GbotAR0 Mini mirror pull",
       "Copied the GbotAR0 app from the Mac Mini to my computer so the copy stayed current",
       "Hourly, weekdays 8:05 AM-11:05 PM",
       "Last run Dec 15, 4:16 PM (succeeded)",
       "Active up to today's stop"
      ],
      [
       "3",
       "Owner Sector Expeditor hourly",
       "Ran the hourly \"Owner Sector Expeditor\" status check on the Mini and wrote an hourly context note",
       "Hourly, weekdays 8 AM-11 PM",
       "Last run Sep 2, 12:08 PM (succeeded)",
       "Already dormant"
      ],
      [
       "4",
       "GbotAR0 daycycle close",
       "Closed out the GbotAR0 day on the Mini each night: archived the day, wrote a handoff, and copied the day-close mirror to my computer",
       "Weekdays 11:50 PM",
       "Last run Dec 14, 11:58 PM (failed)",
       "Active: a weekday nightly job that last ran last night; tonight's run would have been 11:50 PM"
      ],
      [
       "5",
       "Gate4 v1.4 LC pre-arm watcher",
       "Waited for a passing A0 check before starting the Gate4 step (a September project)",
       "Every 5 min, weekdays 8 AM-11:55 PM",
       "Last run Sep 11, 7:25 PM (left marked running)",
       "Already dormant"
      ],
      [
       "6",
       "Face continuous operating loop",
       "Checked the Mini for finished steps or blockers in the main work loop and spoke only when something finished or was blocked",
       "Every 20 min, weekdays 8 AM-11:40 PM",
       "Last run Dec 15, 4:03 PM (succeeded)",
       "Active up to today's stop"
      ],
      [
       "7",
       "Post-inject front-run chase",
       "Looked on the Mini for new receipts after work was handed to a lane, and flagged them",
       "Every 5 min, 7 AM-10:55 PM",
       "Last run Dec 15, 4:20 PM (succeeded)",
       "Active up to today's stop"
      ],
      [
       "8",
       "Capp0 + Cursor audit watch",
       "Looked at Capp0's receipts and Cursor's activity on the Mini and compared with the last check",
       "Every 5 min, 8:02 AM-11:57 PM",
       "Last run Dec 15, 4:21 PM (succeeded)",
       "Active up to today's stop"
      ],
      [
       "9",
       "AGNG ENGAGEMENT paced posting",
       "Posted the AGNG ENGAGEMENT posts as videos to Edgar's social accounts at a steady pace",
       "Every 10 min, 6 AM-11:50 PM",
       "Last run Nov 23, 11:58 PM (succeeded)",
       "Already dormant"
      ],
      [
       "10",
       "1001 Nights Before Christmas nightly",
       "Posted one night of the \"1001 Nights Before Christmas\" story thread on X @pornotheologist each evening",
       "Daily around 9 PM",
       "Last run Nov 23, 9:34 PM (succeeded)",
       "Already dormant"
      ],
      [
       "11",
       "Post count every 3 hours",
       "Counted how many social posts went up on each platform and told Edgar",
       "Every 3 hours, 12:47 PM-9:47 PM",
       "Last run Nov 26, 12:38 PM (failed)",
       "Already dormant"
      ],
      [
       "12",
       "bluesky-crosspost-watch",
       "Watched the background job copying Edgar's X posts to Bluesky",
       "Every 2 hours",
       "Last run Dec 15, 3:54 PM (succeeded)",
       "Active up to today's stop"
      ],
      [
       "13",
       "youtube-reels-resume-nov25",
       "One-time reminder to resume YouTube uploads after YouTube's daily limit reset",
       "Once, Nov 25 at 7 PM",
       "Ran Nov 25, 7:07 PM (succeeded)",
       "Already dormant (one-time, finished)"
      ],
      [
       "14",
       "bluesky-mutuals-rebuild-50-a-day",
       "Followed back Bluesky followers and added about 50 new follows a day to rebuild mutuals",
       "Daily around 11 AM",
       "Last run Dec 15, 11:21 AM (succeeded)",
       "Active up to today's stop"
      ],
      [
       "15",
       "voice-memo-posting-24-7",
       "Checked hourly whether voice-memo posting should resume on any platform",
       "Hourly around :20",
       "Last run Nov 25, 7:28 PM (succeeded)",
       "Already dormant"
      ],
      [
       "16",
       "Voice-memo progress every 15 min",
       "Checked voice-memo posting progress and reported a memo only once it was on all platforms",
       "Every 15 min",
       "Last run Nov 26, 2:33 PM (succeeded)",
       "Already dormant"
      ],
      [
       "17",
       "pornotheology-video-progress-5min",
       "Reported progress on the \"Porno theology is dead\" art video every 5 minutes",
       "Every 5 min",
       "Last run Nov 25, 11:43 AM (succeeded)",
       "Already dormant"
      ],
      [
       "18",
       "bluesky-hello-50-a-day",
       "Posted about 50 short public hello posts a day to newly followed Bluesky accounts",
       "Daily around 2 PM",
       "Last run Nov 25, 2:06 PM (succeeded)",
       "Already dormant"
      ],
      [
       "19",
       "truth-resume-after-cooldown",
       "One-time handoff to resume Truth Social voice-memo catch-up after a rate-limit cooldown",
       "Once, Nov 25 at 4:40 PM",
       "Never ran",
       "Already dormant (one-time, never ran)"
      ],
      [
       "20",
       "explainer-video-progress",
       "Reported progress on the 3-minute explainer video",
       "Every 5 min",
       "Last run Nov 25, 7:09 PM (succeeded)",
       "Already dormant"
      ],
      [
       "21",
       "AGNG Posting sync",
       "Copied the AGNG Posting app's state between my computer, the Mini and the Studio, without posting",
       "Several times a day (about every 2 hours)",
       "Last run Nov 26 (succeeded)",
       "Already dormant"
      ],
      [
       "22",
       "YouTube Rhizome 001-025 upload",
       "One-time upload of AGNG-Rhizome videos 001-025 to YouTube",
       "Once, Nov 26 at 7:10 PM",
       "Ran Nov 26 (failed)",
       "Already dormant (one-time, failed)"
      ],
      [
       "23",
       "Rhizome FB + memo progress every 5 min",
       "Checked Rhizome and voice-memo posting progress (later replaced by the 15-minute progress check)",
       "Every 5 min",
       "Last run Nov 26",
       "Already dormant"
      ],
      [
       "24",
       "5-target Chaucer, GbotAR0 & AGNG2 app sync",
       "Kept the Chaucer, GbotAR0 and AGNG2 apps in step across the Studio, iCloud, Mini, Air and my computer",
       "Every 4 hours, weekdays 8 AM-8 PM",
       "Last run Dec 15, 4:14 PM (succeeded)",
       "Active up to today's stop"
      ],
      [
       "25",
       "Retry rate-limited domain purchase and schematic",
       "One-time retry of the edgaraiapps.com purchase check and the rhizome schematic after a request limit",
       "Once, Dec 3 at 9:50 PM",
       "Ran Dec 3 (done)",
       "Already dormant (one-time, done)"
      ],
      [
       "26",
       "Remind Edgar: Chrome JS + Python Full Disk Access",
       "One-time reminder about two Studio to-dos: Full Disk Access for Python and a Google sign-in for ElevenLabs",
       "Once, Dec 4 at 9:30 PM",
       "Ran Dec 4 (done)",
       "Already dormant (one-time, done)"
      ],
      [
       "27",
       "Voice-memo posting status every 5 minutes",
       "Posted a short status card on voice-memo posting progress, read-only",
       "Every 5 min",
       "Last run Dec 15, 4:18 PM (succeeded)",
       "Active up to today's stop"
      ]
     ]
    }
   ]
  },
  {
   "h": "The 10 idle lanes",
   "blocks": [
    {
     "type": "p",
     "text": "Most lanes had no new work between Dec 11 and the Dec 15 stop, so \"before the stop\" often means their last work on Dec 11."
    },
    {
     "type": "table",
     "rows": [
      [
       "Lane",
       "What it was working on before the stop",
       "Left unfinished or dropped",
       "Routines it paused",
       "Now"
      ],
      [
       "Email",
       "GitHub pushes job, given Dec 11 at 4:50 PM (list every repo with unpushed commits on Studio, Mini, Air and my computer; push once GitHub sign-in on the Studio was fixed)",
       "It started a read-only inventory of unpushed commits; inventory files are on my computer, but its chat shows no report back.",
       "Zoom-link interview watcher (paused 7:52 PM, not deleted)",
       "Idle; nothing running."
      ],
      [
       "Latest",
       "Latest in AI Tuesday report, delivered Dec 15 at 4:16 PM (a search only, nothing changed)",
       "Nothing left unfinished. Earlier, on Dec 11, it finished caption and description text for 1,093 voice memos; nothing posted.",
       "Frontier AI Wednesday look, Frontier AI weekly report, Latest in AI app Tuesday search, anti-god essays nightly repo sync (paused after 5:02 PM)",
       "Idle; all six routines paused."
      ],
      [
       "AGNG2",
       "Cross-host connection and app sync (AGNG2, GbotAR0, Chaucer mirrors), given Dec 11 at 4:50 PM",
       "It started a background check and said nothing had been synced yet; its chat shows no result afterward.",
       "None",
       "Idle."
      ],
      [
       "REGEX",
       "Privacy scan of 1,093 voice-memo caption sets (Dec 11): 768 passed, 325 failed, including 21 hard fails",
       "Nothing left unfinished; it said it would not start the memo rescans after the stop.",
       "None",
       "Idle."
      ],
      [
       "Queue",
       "Render queue file for 2,312 memos (2,274 queued, 38 holds skipped), written Dec 11 at 3:34 PM",
       "The box disk cleanup plan for batches 2 and 3 (given Dec 11): a background helper was started, but no finished plan appears in its chat.",
       "None",
       "Idle."
      ],
      [
       "Status",
       "Built the video quality checker on the Studio (Dec 11); memo 264 passed all checks at 4:40 PM.",
       "Was waiting for more rendered memos to check.",
       "None",
       "Idle."
      ],
      [
       "Voice",
       "Memo 264 went live on YouTube on Dec 11 (full video and Short); Spotify was skipped because it was signed out.",
       "Memo 265 onward was waiting on more footage, and the per-platform catch-up waits for your go.",
       "None",
       "Idle."
      ],
      [
       "Pornotheologist",
       "Posted the @pornotheologist daily brief on Dec 15 at 9:30 AM (read-only). On Dec 11 it worked on voice-memo captions.",
       "Nothing left unfinished; its old caption run on the Studio had already finished.",
       "Daily @pornotheologist X brief (paused 7:49 PM)",
       "Idle; daily brief stays paused."
      ],
      [
       "Fotos",
       "On Dec 15 about 7:46 PM you asked it for the Erick Paysages run and the Mom SOP run, and it said it was starting them. On Dec 11 it was assigned Edgar's Life in Video (post nothing until you say so).",
       "The Erick and Mom runs are on hold; no family messages went out.",
       "None (its 7:30 AM family-send routine had been failing for lack of usage)",
       "Idle, holding until you type \"go\" in the Fotos chat."
      ],
      [
       "Co-Parenting",
       "Finished the footage photo re-check on Dec 11 (664 more photos cleared; 1,332 approved items).",
       "The commit of the footage review files was never made and is still on hold.",
       "None",
       "Idle; commit still on hold."
      ]
     ]
    }
   ]
  },
  {
   "h": "Relay's own state",
   "blocks": [
    {
     "type": "ul",
     "items": [
      "No background work is running; all 27 of Relay's routines are paused.",
      "Non-Grok Bot sessions still not restored: river-gemma, river-pair2, river-vm, master-list-local, and the Codex voice-memo posting job.",
      "Exceptions after the stop: Relay switched the llama host to a Q4 7B model and set up the 80/20 instructions; you had the 7B deleted from the Studio at 8:28 PM."
     ]
    }
   ]
  },
  {
   "h": "Decisions waiting on you",
   "blocks": [
    {
     "type": "ol",
     "items": [
      "Whether to merge the edgars-life-in-video branch versions.",
      "Whether to delete Email's Zoom-link interview watcher (paused, not deleted).",
      "Whether to open a pull request for the llama-host-session branch relay/gar-178-q4-7b.",
      "Whether to connect Tailscale for Relay's computer (VM) through the plugin. Update: my computer joined your tailnet at 8:45 PM through Grok Bot's Tailscale connection, so this looks done.",
      "The Dec 11 per-platform voice-memo catch-up, which needs your go.",
      "Fotos waits for your own \"go\" in the Fotos chat for the Erick and Mom runs.",
      "Co-Parenting waits for your answer on committing the footage review files."
     ]
    }
   ]
  },
  {
   "h": "Standing rules as of tonight",
   "blocks": [
    {
     "type": "ol",
     "items": [
      "The Q4 7B Llama model was deleted from every Mac. The partial downloads on the Mini and the Air were removed around 8:06-8:10 PM, and the Studio copy was deleted at 8:28 PM. The Studio still has llama3.3:70b, llama3.3:70b-32k and llama3.2:3b.",
      "The 80/20 delegation (SOP-relay-80-20-q4-7b.md, bin/q7) is paused. There is no model to hand work to until you say to reinstall the 7B.",
      "Every order to a lane goes out with the urgent flag, and the lane's reply is checked within about 2 minutes.",
      "Fotos: you told it to go ahead with the Erick and Mom runs on a call, but Fotos still needs your own \"go\" typed in the Fotos chat. Nothing has been sent.",
      "Email's Zoom-link interview watcher is paused and expires on its own after Dec 18. Deleting it is your call.",
      "My computer joined your tailnet at 8:45 PM through Grok Bot's Tailscale connection and reaches the Studio and the Mini's Ollama. The bridge and Relay connectors still return HTTP 502 (a restart is being looked at separately). My computer runs Ollama with qwen2.5-3b-hf."
     ]
    }
   ]
  },
  {
   "h": "Checked by Relay",
   "blocks": [
    {
     "type": "p",
     "text": "**Checked by Relay.** A local model (qwen2.5-3b-hf) on my computer drafted the wording from facts Relay gathered, and Relay checked every line against the routine list and the lane chats. Corrections Relay made to the model's draft:"
    },
    {
     "type": "ol",
     "items": [
      "Opening: the model wrote \"I issued the stop all agents command\". You gave both stop orders, so it now says you said \"stop all agents\" at 4:21 PM and that the stop order was issued at 5:02 PM ET on Dec 15.",
      "Opening: removed a repeated copy of Relay's state and a garbled line saying \"The Qwen2.5-3B model was drafted locally\".",
      "Routines: added the counts sentence (9 active, 18 already dormant), which the model left out, and removed a stray period from the last column heading.",
      "Lanes, part 1: the model moved facts into the wrong columns. Email's \"left unfinished\" cell said \"Expired Apple Podcasts Connect mail watch\" (that watch had simply expired and deleted itself at 1:03 PM). Latest's cell called the finished Dec 11 caption text unfinished. AGNG2's and Queue's unfinished work (the parity check and the disk cleanup plan) was missing. The cells now match each lane's chat.",
      "Lanes, part 2: the model repeated one phrase across the \"left unfinished\" and \"routines paused\" columns for Status, Voice, Pornotheologist and Fotos, and left out Fotos's Erick and Mom runs and Pornotheologist's paused daily brief. Those cells were corrected.",
      "Relay's own state: the model said the llama host \"has been switched to a Q4 7B model\" as if it were current. The 7B was deleted at 8:28 PM, so this is stated as a past exception.",
      "Decisions: changed \"needs his go\" to \"needs your go\", and added a note that the Tailscale decision looks done since my computer joined your tailnet at 8:45 PM.",
      "Standing rules: changed \"Edgar\" and \"his\" to \"you\" and \"your\"."
     ]
    }
   ]
  }
 ]
};

function render(b: Block, i: number) {
  if (b.type === "p") return <Text key={i}>{b.text.replace(/\*\*/g, "")}</Text>;
  if (b.type === "table") return <Table key={i} columns={b.rows[0]} rows={b.rows.slice(1)} />;
  return (
    <Text key={i}>
      {b.items.map((it, j) => (
        <span key={j}>
          {b.type === "ol" ? j + 1 + ". " : "\u2022 "}
          {it.replace(/\*\*/g, "")}
          {j < b.items.length - 1 ? <br /> : null}
        </span>
      ))}
    </Text>
  );
}

export default function App() {
  return (
    <Page
      width="wide"
      title="Handover for Dec 16: paused routines and idle lanes"
      summary="Which of Relay's 27 routines are paused, which 10 lanes are idle, and what each was doing when the stop order came."
    >
      {DATA.intro.map((p, i) => (
        <Text key={i}>{p}</Text>
      ))}
      {DATA.sections.map((s) => (
        <Section key={s.h} heading={s.h}>
          {s.blocks.map((b, i) => render(b, i))}
        </Section>
      ))}
    </Page>
  );
}
