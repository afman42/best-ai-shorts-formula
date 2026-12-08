# The Held Digit: a repeatable 30-second AI Short
A production recipe for “I Let My AI Farm a Testnet While I Slept.”
Format: 1080 × 1920, 30 fps, exactly 900 frames; episode 001.
All example balances and receipts are invented Morrow devnet fixtures; tETH has $0 value.
Every screenshot carries “SIMULATED TESTNET • $0 VALUE”; never present fixtures as live results.

## 1. The three locks in one screen
| Lock | Fixed across every episode | Daily variable |
| --- | --- | --- |
| Hook | Alarm at 06:00; covered ending balance; cost question by 2.0s | Agent task and starting balance |
| Caption | Inter ExtraBold; three-word chunks; cyan evidence, amber failure | Verbs, timestamps, quantities |
| Retention | Actions at 4/9/18s; re-hooks at 8/15/22s; reveal at 26s | Three actions, one failure, final balance |
Keep the 30-second grid and the exact spoken hook word “Cost?” for episodes 001–005.
Change exactly one story slot per daily production: the agent's assigned task; all other episode structure stays locked.
Balance, receipts and failure are consequences of that task, not independent experiments.
A usable story has exactly 3 timestamped action receipts, 1 documented failure receipt and 1 fee-reconciled balance.
Reject a story unless all 5 evidence units are visible in the final MP4; never invent live evidence.
For a simulation, use a wholly synthetic ledger and keep “SIMULATED TESTNET • $0 VALUE” visible in every frame.
Export exactly 900 frames at 1080 × 1920, 30/1 fps; pass only if duration is exactly 30.000 seconds.

## 2. LOCK 1 HOOK (0.0–2.0s)
Opening frame: charcoal #101820 canvas; no stock footage or face.
Phone silhouette occupies x=140–700, y=230–1190; camera is locked, frontal, 100% scale.
Alarm reads 06:00 in white at x=210, y=350; 144 px digits.
Wallet card overlaps the phone at x=180, y=620, width=650, height=330.
Its visible row reads “1.2500 → •.•••• tETH”; only the final value is covered.
Only moving element: a 24 px cyan alarm ring centered at x=740, y=422 translates ±6 px at 6 Hz for 0.0–0.6s.
Use 2 px hard-edged card borders with 0 px feather; render all white text on #101820 and the balance mask at #101820, 100% opacity.
A fixed 32 px upward arrow sits beside “RECEIPTS: 4”; it never animates and is never labeled “GAIN.”
First spoken template: “My AI [past-tense task]. Cost?”
First on-screen template: “MY AI [TASK] / OVERNIGHT / COST: ?”; reveal chunks with speech.
Variant 1: “My AI farmed. Cost?”
Variant 2: “My AI minted. Cost?”
Variant 3: “My AI bridged. Cost?”
Speak “My AI [task]” at 0.2s and “Cost?” at 1.3s. Render only the three-word setup at 170 words/min; its clip must end by 1.25s.
Keep hook audio within 0.2–2.0s; pass only if “Cost?” starts at 1.3s (frame 39) and ends by 2.0s.
Open loop: how much native test currency disappeared while the agent worked?
Pay it off at exactly 26.0s, frame 780: unmask final balance and show the cost subtraction.
Keep final-balance digits fully masked in every frame 0–779 and in all thumbnails; reveal first at frame 780 (26.0s).
Ban logos and episode slates in frame 0: they replace the alarm or covered balance in the required opening composition.
Ban any intro card and any scale change during 0.0–2.0s: use the locked 100% crop for all 60 frames.
Mute test: show 0–2s once to 3 people; 3/3 must identify overnight AI work and unknown cost.
Ask each person “What are you waiting to learn?”; pass only if 3/3 say cost or final balance.
Thumbnail test: shrink frame 0 to 180 × 320; 3/3 must read 06:00 and see covered digits.
If either test fails, enlarge the wallet card by exactly 10% and repeat with 3 new viewers; if any test still fails, do not export.

## 3. LOCK 2 CAPTIONS
Default: line captions in chunks of 1–3 words; never animate each syllable.
Use word-by-word only for an isolated 3-step command where order changes meaning.
That exception displays exactly 1 word at a time for 300–600 ms, with no bouncing.
This example uses line chunks throughout; timestamps remain evidence labels above captions.
Font: Inter ExtraBold, weight 800, size 4.0% of frame height = 76.8 px at 1920.
Use 77 px in the editor; line height 1.08; tracking 0; all-caps captions.
Maximum 2 lines, 3 words per line and 21 characters per line including spaces; if any limit fails, rewrite the caption, never shrink the 77 px font.
Caption box: x=108–864, y=1190–1450; center at x=486, bottom anchor y=1450.
Keep all meaning inside x=108–864, y=230–1450 for the 9:16 interface.
Reserve x=900–1080 for buttons and y=1500–1920 for platform labels.
Evidence labels: Inter Bold 700, 58 px (3.02% height), inside x=108–864, y=460–1100.
Simulation label: Inter Bold 700, 42 px (2.19%), x=108, y=240; always visible.
Text base #FFFFFF; opaque caption backplate #101820, padding 18 px, radius 12 px.
Stroke: #000000, 4 px outside; shadow: #000000 at 70%, x=0, y=4 px, blur=8 px.
Colour whitelist: cyan #5CE1E6 for HH:MM timestamps, numeric quantities and CLAIMED, CONFIRMED, APPROVED, STAKED or PAUSED; amber #FFD166 for FAILED, ZERO or WASTED.
Highlight at most 1 whitelisted word per line and 2 per chunk; all other words stay #FFFFFF.
In the applied table, **bold** marks colour: amber for failure words, cyan otherwise.
Never put more than 1 bold word on a rendered caption line; split any multi-highlight phrase into sequential chunks before rendering.
Each caption chunk appears once, starts 50 ms before its first spoken word (nearest frame), and remains 300–1200 ms.
For speech longer than 1200 ms, split at a word boundary into chunks of 1–3 words; do not duplicate or flash a chunk to fill silence.
Table rows are one-second edit cells; captions may persist into the next cell.
Align each spoken phrase to its listed cell; caption lead-in can enter the previous cell.
Times use 24-hour HH:MM with leading zeroes; quantities use 4 decimals for tETH.
Write “1.2470 tETH,” “12 SEED,” and “0.0030 tETH”; never “$1.2470” or “profit.”
Use the same decimal precision on starting, final and fee values; do not abbreviate decimals.
Accessibility gate: every text colour against its actual backplate must reach WCAG 4.5:1.
White, cyan and amber on #101820 exceed 4.5:1; never remove the opaque backplate.
Run a caption-only check with audio muted: pass only if a reviewer writes all 3 actions, the failure cause and final fee correctly (5/5 facts).

## 4. LOCK 3 RETENTION
Each row below is [second, second+1); the applied table supplies the actual words.
| Second | Required beat | Attention job |
| --- | --- | --- |
| 0 | Alarm + covered wallet | Show consequence first |
| 1 | Overnight task + cost question | Open cost gap |
| 2 | Starting balance | Establish baseline |
| 3 | Timeline arrives | Promise three receipts |
| 4 | 02:00 action begins | Evidence 1 |
| 5 | Action result | Explain receipt |
| 6 | Gas chip | Establish cost mechanism |
| 7 | Covered total | Keep cost gap open |
| 8 | Re-hook: warning tab | Open failure gap |
| 9 | 03:30 action begins | Evidence 2 |
| 10 | Failure state | Name one failure |
| 11 | Allowance inspection | Explain cause |
| 12 | Receipt gas | Quantify consequence |
| 13 | Frozen automation queue | Hold cause on screen |
| 14 | Retry candidate | Plant recovery gap |
| 15 | Midpoint re-hook | Ask whether retry doubles cost |
| 16 | Policy gate | Show bounded recovery |
| 17 | Exact approval | Explain changed state |
| 18 | 05:00 action begins | Evidence 3 |
| 19 | Successful stake | Close recovery gap |
| 20 | Staked amount | Confirm useful result |
| 21 | Receipt ledger | Prepare arithmetic |
| 22 | Re-hook: “Gas still counts” | Return to cost gap |
| 23 | Fee 1 | Start cost subtotal |
| 24 | Fee 2 | Show failed-work cost |
| 25 | Fee 3 + total | Complete fee sum |
| 26 | Final balance unmasked | Close original gap |
| 27 | Result held | Give 2 seconds to read |
| 28 | Tomorrow's preflight question | Invite a specific reply |
| 29 | Reset to opening composition | Reopen cost on replay |
Change the visual at least every 2.0 seconds: make cuts at 0, 2, 4, …, 22, 26 and 28 seconds; fee cards also cut at 23, 24 and 25 seconds.
Allow 1-second cuts at 23/24/25s; every cut is hard, with no transition longer than 2 frames.
Audio cue onsets are exactly 0/4/8/12/16/20/24/28s; use a 120 ms dry click at each onset except the 0s alarm and 12s error tick.
Alarm is a 120 ms, 880/660 Hz two-tone cue; error tick is a 120 ms 220 Hz sine; all other clicks are 120 ms noise bursts.
Set cue peaks to −28 dBFS and voice peaks to −16 dBFS before final mastering; no music bed.
Information-gap ladder: cost question at 1.3s → failure cause at 8s → recovery at 15s → cost reminder at 22s.
Close the failure cause at 11s and recovery at 19s; leave only the balance-cost gap open until 26s.
Midpoint template at 15s: “Would retrying cost [penalty]?”; example: “Would retrying cost double?”
Each re-hook adds a visible changed state: warning tab, retry fork, then gas ledger.
At 26.0s show “1.2500 − 0.0030 = 1.2470 tETH” and “12 SEED staked.”
At 28.0s speak “Preflight?” and at 29.0s speak “Or retry?”; both clips must end by 29.65s.
Display the comment prompt “Tomorrow: PREFLIGHT or RETRY?” above captions from 28.0–29.8s.
Episode 002 must answer “Did preflight save gas?” at exactly 26s using the measured receipt comparison.
At 29.8s (frame 894), replace the composition with the exact frame-0 still through frame 899 (6 frames inclusive).
Pass the loop-frame test only if decoded RGB pixels of frame 899 equal frame 0 at all 1080 × 1920 positions.
Opening alarm motion starts again on replay; end audio at a zero crossing by 29.95s.
Hold the paid-off balance for 26.0–28.0s before resetting; replay cannot erase the answer.

## 5. TOOLCHAIN: exact settings and 45-minute rerun
These are prescribed production settings, not a claim that an MP4 accompanies this entry.
Script: ChatGPT, GPT-4.1, temperature 0.2, top_p 1, max output 1600 tokens.
Save model ID and raw answer locally; no tools, browsing or hidden chain-of-thought request.
Prompt: “Fill this 30-second grid for task [TASK] using only ledger [LEDGER].”
Append: “Keep each spoken line under 12 words. Reveal balance only at 26s.”
Append sections 2–4 and the prior episode grid; reject any answer changing locked timings.
Image generation: local Inkscape 1.3 SVG editor, page 1080 × 1920 px, sRGB, no bleed.
Generate 6 vector evidence boards from rectangles and editable text: alarm, claim, failure, retry, stake, ledger.
Use #101820 backgrounds, #FFFFFF type, 12 px card radii; reuse section 2 coordinates.
Video generation: Kdenlive 24.02 title clips from those boards; no generative video or camera motion.
Project: 1080 × 1920 progressive, 30/1 fps, square pixels, Rec.709; duration 900 frames.
Animate only the alarm ring with a 6 Hz sine offset x=round(6 sin(2π·6·frame/30−π/10)) px, keyframed every output frame 0–18; hold its frame-0 x offset from frame 18 through 899.
All other changes are hard cuts.
Voice: espeak-ng 1.52, voice en-us, speed 155 words/min, pitch 42, amplitude 100.
Render the first three-word setup separately at 170 words/min; verify it ends by 1.25s before the 1.3s “Cost?” cue.
Render each nonempty spoken cell separately with: espeak-ng -v en-us -s 155 -p 42 -a 100 -w line.wav "[LINE]"; override -s 170 only for “My AI [task].”.
Convert to PCM WAV, mono, 48 kHz in Audacity 3.4; trim silence to 20 ms before and 40 ms after.
Place each clip at the listed cell's start, except the first line at 0.2s and “Cost?” at 1.3s.
Use one syllable for the task verb if the setup exceeds 1.25s after +10% tempo; if it still exceeds 1.25s, block export until a shorter task phrase passes the timing gate.
If any other clip crosses the next spoken cue, apply Change Tempo, preserve pitch, at most +10%.
If it still crosses, shorten the line to at most 4 words and re-render; never shift the beat.
Voice delivery is synthetic, neutral, with no music; do not clone a real person's voice.
Captions: Subtitle Edit 4.0, manual SRT chunks; no auto-caption transcription required.
Burn captions as Kdenlive title clips using section 3's preset; SRT is the timing reference.
Subtitle Edit does not supply final font styling; verify the burned titles, not the SRT preview.
Edit/export: Kdenlive, H.264 libx264, High profile, level 4.2, yuv420p, CFR 30 fps.
Use two-pass video at 12 Mb/s, maximum 16 Mb/s, buffer 24 Mb; keyframe interval 60.
Audio export: AAC-LC, stereo, 48 kHz, 192 kb/s; pan mono voice centrally.
Mix voice at −16 LUFS integrated, cues 12 dB below voice; final master −14 LUFS integrated.
Apply final loudness normalization and limiter in Audacity; true peak ceiling −1 dBTP.
Measure the full 30-second master; pass within −14 ±0.5 LUFS and peak ≤−1 dBTP.
Names: ep001_farm_script.md, ep001_farm_ledger.csv, ep001_farm.srt, ep001_farm_v01.mp4.
Increment episode number daily; increment v01 only on export revisions; retain source project.
| Minutes | Next-day action | Exit criterion |
| --- | --- | --- |
| 00–05 | Select task; inspect three receipts | Baseline minus native fees equals final balance |
| 05–10 | Fill script grid with GPT-4.1 | 3 actions, 1 failure, no line ≥12 words |
| 10–16 | Replace text on six vector boards | Correct times; covered final digits |
| 16–23 | Render voice and cue WAVs | Every clip ends before next spoken cue |
| 23–30 | Replace captions and boards in saved project | Re-hooks remain at 8/15/22s |
| 30–35 | Run mute and thumbnail tests | Both section-2 tests pass |
| 35–40 | Export and measure audio | 900 frames, 1080 × 1920, loudness passes |
| 40–45 | Watch at 1× with audio, then muted | Reveal at 26s; end/start frame match |
At minute 45, publish only if every exit criterion passes; otherwise keep the prior export and block this episode.

## 6. APPLIED BEAT BY BEAT: I Let My AI Farm a Testnet While I Slept
Fixture ledger: initial 1.2500 tETH; no native transfers or faucet inflows during this run.
02:00 claim 12 SEED: 0.0006 tETH gas; 03:30 stake reverted: 0.0004 gas, allowance zero.
05:00 approve exactly 12 SEED and stake: 0.0020 gas combined; stop after confirmed receipts.
Native fees total 0.0030; ending native balance 1.2470; staked SEED balance 12.
Agent policy: one recovery attempt, maximum 0.0050 tETH gas for the run; no private keys on screen.
Evidence panels are local simulated fixtures; clock labels indicate scheduled transaction times.
Each row labeled 0–29 covers [n,n+1); row 30 records the exact 30.000s playback boundary. The table must contain every integer label 0 through 30 once, in order.
A dash means no new speech/caption; keep the previous evidence board unchanged until the next listed cut.
| Second | Frame | Spoken line | On-screen caption | Re-hook / loop note |
| --- | --- | --- | --- | --- |
| 0 | 06:00 alarm; masked wallet | My AI farmed. | MY AI FARMED | Frame 0 saved; speech starts 0.2s |
| 1 | Same; alarm stops at 0.6s | Cost? | OVERNIGHT → COST: ? | Caption at 1.25s; spoken question at 1.3s |
| 2 | Baseline card, final digits masked | — | START: **1.2500** tETH | Baseline only |
| 3 | Three-tab timeline slides in by cut | Three receipts. | THREE RECEIPTS | Promise evidence |
| 4 | 02:00 claim receipt | Two: claimed twelve SEED. | **02:00** / CLAIMED 12 SEED | Action 1, one spoken line |
| 5 | Receipt confirms SEED credited | — | **CONFIRMED** | Same receipt; new state label |
| 6 | Gas chip reads 0.0006 tETH | — | GAS: **0.0006** tETH | One fee, no final balance |
| 7 | Masked total; warning tab appears | — | TOTAL: ? | Cost held |
| 8 | Warning tab fills wallet card | One receipt failed. | ONE RECEIPT **FAILED** | Re-hook 1: cause gap |
| 9 | 03:30 reverted stake receipt | Three-thirty: staking failed. | **03:30** / STAKING **FAILED** | Action 2; wrap after slash so each line has 1 highlight |
| 10 | Error label; 12 SEED still liquid | — | STAKING **FAILED** | Failure stays legible |
| 11 | Allowance field outlined | Allowance was zero. | ALLOWANCE WAS **ZERO** | Single failure explained |
| 12 | Failed receipt gas highlighted | — | GAS: **0.0004** tETH | Revert still consumes gas |
| 13 | Automation queue paused | — | QUEUE **PAUSED** | Show bounded pause |
| 14 | Retry fork: approve / stop | — | APPROVE OR STOP? | Recovery gap |
| 15 | Fork stays; second receipt ghost | Would retrying cost double? | COST DOUBLE? | Midpoint re-hook |
| 16 | Gas cap policy card | — | CAP: **0.0050** tETH | Limit defined |
| 17 | Exact-amount approval card | — | APPROVE **12** SEED | Only needed allowance |
| 18 | 05:00 approve-and-stake receipts | Five: approved, then staked. | **05:00** / APPROVED → STAKED | Action 3, one spoken line |
| 19 | Stake receipt turns confirmed | — | STAKE **CONFIRMED** | Recovery gap closes |
| 20 | Stake position card | Twelve SEED staked. | **12** SEED STAKED | Result without native balance |
| 21 | Three fee rows, totals masked | — | THREE GAS RECEIPTS | Prepare audit |
| 22 | Gas ledger replaces position | Gas still counts. | GAS STILL COUNTS | Re-hook 3: cost returns |
| 23 | First fee row lights cyan | — | CLAIM: **0.0006** tETH | Fee 1 |
| 24 | Second fee row lights amber | — | **WASTED** / 0.0004 tETH | Fee 2; same single failure |
| 25 | Third row plus summed fees | — | RETRY: **0.0020** tETH → TOTAL: **0.0030** tETH | Two sequential chunks; no final digits |
| 26 | Unmask 1.2470; show full subtraction | Fees: 0.0030 tETH. | SPENT **0.0030** tETH | Original loop pays off at 26.0s |
| 27 | Hold arithmetic + 12 SEED position | — | LEFT: **1.2470** tETH | Full 2-second result hold |
| 28 | Question card above caption | Preflight? | CAN PREFLIGHT / SAVE GAS? | Comment card: PREFLIGHT or RETRY? |
| 29 | Question until 29.8; then frame-0 still | Or retry? | OR RETRY? | Spoken clip ends by 29.65s; last 6 frames match frame 0 |
| 30 | Playback boundary: opening alarm resumes | — | — | Endpoint; frame-0 pixels repeat |

## 7. SERIES CARRY-OVER
Episode label EP001 appears at 2s inside the baseline card; increment to EP002 at the next run.
Visual signature: cyan alarm ring, charcoal wallet, one opaque balance mask; reuse exact coordinates.
Audio signature: same 120 ms two-tone alarm at 880/660 Hz and eight scheduled cues.
EP002 task: add an allowance preflight; answer “Did it save gas?” at 26s against EP001's 0.0004 wasted fee.
EP003 task: batch claims; EP004 task: stop on a gas threshold; EP005 task: test a cooldown.
Carry the same hook syntax, caption preset and 8/15/22/26-second timing into all 5 episodes.
Track after 48 hours, with at least 1,000 feed impressions and 300 video starts per episode.
Below either sample minimum, mark INSUFFICIENT and collect another 48 hours; do not judge the formula.
Viewed-vs-swiped = viewed / (viewed + swiped); average view duration % = average seconds / 30 × 100.
Loop rate = starts that replay frame 0 after reaching frame 899 / starts reaching frame 899 × 100.
Use player replay events when available; if fewer than 1 start reaches frame 899, mark loop rate N/A; never infer it from AVD.
KEEP only when viewed ≥70%, AVD ≥85% and measured loop rate ≥15%.
TWEAK when viewed ≥55%, AVD ≥65% and measured loop rate ≥5%, but at least 1 KEEP threshold fails.
HOLD when any TWEAK floor fails in 1 eligible episode; collect a second eligible episode before a kill decision.
KILL the variant when any measured TWEAK floor (viewed 55%, AVD 65%, loop 5%) fails in both of 2 consecutive eligible episodes.
With N/A loop data, KEEP requires viewed ≥70% and AVD ≥85%; loop cannot trigger TWEAK or KILL.
Change exactly 1 production variable per matched 2-episode pair; before the pair, record 1 target metric (viewed-vs-swiped, AVD or loop rate).
Example: mask width 650→715 px; hold all other settings and the task/ledger constant.
Compare the same task/ledger in the pair; resume daily task changes only after choosing a variant.
Keep the changed value only if its recorded target metric rises by ≥5 percentage points and neither other measured metric falls by >3 percentage points.
If either condition fails, revert to the earlier value; log the three metric results for both episodes and the changed value.

## 8. Failure fixes
| Symptom | Lock at fault | Exact fix |
| --- | --- | --- |
| Mute test gets 2/3 cost answers | Hook | Enlarge wallet 10%; rerun with 3 new viewers |
| Viewed <55% with passing mute test | Hook | Test mask width 650→715 px for 1 controlled pair |
| Text overlaps buttons at 180 × 320 | Caption | Restore x≤864, y≤1450; reject export until clear |
| Caption disappears before reading | Caption | Raise chunk hold to 600 ms; keep ≤3 words |
| AVD <65%; drop around 15s | Retention | Restore retry fork exactly at 15s; remove 2s of duplicated receipt hold |
| Final digits appear before 26s | Retention | Mask every early digit instance; inspect frames 0–779 |
| Loop <5% twice | Retention | Restore identical frames 899/0 and finish speech by 29.65s |
| Fee subtraction does not reconcile | Retention | Re-sum fees; require exactly 0.0000 tETH discrepancy before replacing the 26s card |
