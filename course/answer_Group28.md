# Case Study 4: Simulating Societies with LLM Agents

**Student name(s):** Naixin Wang, Siwen Zhang

**Student number(s):** s4657128, s4683226

**Date:** 1 Dec 2026

**Models used:** Model A: qwen3:4b-instruct-16k (Qwen3:4b-instruct via Ollama, 16,384-token runtime context) | Model B: gpt-5.4-mini (OpenAI API)

---

## Exercise 1: Shaping Agent Personalities

We compared three ways of making Bernard a difficult, confrontational manager: abstract adjectives, a backstory with explicit behavioural descriptions, and concrete dialogue/action examples. Each condition began from a separate copy of `base_cafe_spiral`; Dolores and Maeve retained their supplied personalities. All three conditions used Model A. Because the baristas arrived late, we extended the observation periods to obtain conversations with Bernard; the actual durations and limitations are reported in Section 1.5. Excerpt timestamps below are conversation start times from the movement records, rather than the slightly later creation times of the corresponding chat memories.

### 1.1 Version 1

**Prompting style used:** Adjectives only in `innate`; `learned` is an empty string.

**`innate` field:**

> picky, irritable, impatient, bad-tempered, harsh, bossy

**`learned` field:**

> ""

**Sample conversation excerpts (2–3):**

**Excerpt 1: impatience and criticism - 2023-02-13T10:39:10** ([transcript](../analysis/ex1/ex1_bernard_v1.txt#L224))

> Maeve Millay: Good morning, Mr. Lowe. The coffee supplies are all ready—just what you asked for. I was about to head to the back to check the station, if you need anything else, I can grab it right away.
Bernard Lowe: Maeve, you're always a few minutes behind schedule. The supplies should be checked before you even start serving. Get back to the counter and start the morning rush—no delays. I need the espresso machine tested by 8:05, and I expect the oven to be at 350 degrees by 8:10. Don't waste time.

**Excerpt 2: controlling task instructions - 2023-02-13T10:59:10** ([transcript](../analysis/ex1/ex1_bernard_v1.txt#L264))

> Bernard Lowe: Dolores, the espresso machine needs to be ready by 8:05. You're setting up the beans, but you're not checking if the machine is powered and calibrated. Do it now or I'll have to step in and do it myself.
Dolores Abernathy: Yes, sir. I'm checking the machine right now and will make sure it's powered and calibrated before 8:05. I'll let you know when it's ready.
Bernard Lowe: Good. Keep an eye on the water level too—last week we had a spill because the reservoir was low. I don't want to see that happen again.

**Excerpt 3: appreciation despite the harsh persona - 2023-02-13T11:31:10** ([transcript](../analysis/ex1/ex1_bernard_v1.txt#L324))

> Bernard Lowe: Maeve, I'll be checking the oven temperature by 8:10, so keep an eye on the counter and make sure the flow stays steady. If anything looks off, just flag it right away. I appreciate your focus—staying here, serving customers, and keeping things running smoothly. That’s what matters most.
> Maeve Millay: I'll keep an eye on the counter and make sure the espresso machine is ready by 8:05, just as you said, Mr. Lowe. I’ll also stay attentive to the customers and serve them smoothly. Thank you for clarifying your expectations—this helps me stay focused and do my part without distraction.

### 1.2 Version 2

**Prompting style used:** Full sentences in `learned`, combining a backstory with recurring behavioural patterns; `innate` is an empty string.

**`innate` field:**

> ""

**`learned` field:**

> Bernard grew up with an army general father who demanded immediate obedience and tolerated no mistakes. After his father died ten years ago, he pursued his passion for coffee and began running Hobbs Cafe. He notices every small mistake and rarely finds his employees’ work satisfactory. He dictates how tasks should be done, expects immediate results, and interrupts explanations. He becomes irritated easily, loses his temper over minor delays, and criticizes employees harshly. He demands high standards but offers neither praise nor pay raises. Bernard believes most customers cannot appreciate good coffee and responds impatiently to complaints. His marriage ended last year, and his young son, with whom he has never been close, now lives with his former wife.

**Sample conversation excerpts (2–3):**

**Excerpt 1: restricting employee initiative - 2023-02-13T09:51:50** ([transcript](../analysis/ex1/ex1_bernard_v2.txt#L209))

> Maeve Millay: Good morning, Mr. Lowe. I just saw you starting to prepare the daily menu board. I'm here to help set up the oat milk latte station with the new cinnamon and cardamom blend. I'll make sure the scones are fresh and the checklist is visible before the morning rush.
> Bernard Lowe: Maeve, the oat milk latte station is already set up. I just checked the checklist—there's no need for you to handle it. The scones are fresh, but you're not to touch anything unless I specifically instruct you. And don't even think about making a single mistake. If the blend is off, the scones will be cold, and I will not tolerate that. Now, go to your station and start preparing. I'll be watching.

**Excerpt 2: rejecting explanations and demanding discipline - 2023-02-13T10:34:10** ([transcript](../analysis/ex1/ex1_bernard_v2.txt#L264))

> Bernard Lowe: Dolores, you're already walking in. The oat milk latte station is ready. Set it up immediately. No checklists. No explanations. Just action. I expect the drink prepared and reported back within three minutes. Any hesitation—any sign of delay—is a failure of discipline.
Dolores Abernathy: Yes, sir. The station is ready. I'll set it up immediately and prepare the drink as instructed.
Bernard Lowe: Dolores, I’ve seen you offer checklists before. I know you believe they help, but they’re a sign of hesitation. The routine must be followed without pause. If you don’t act immediately, you’re not just failing your shift—you’re failing the standard. I expect the drink ready and reported back in three minutes. No more talk. No more delays. Just action.

### 1.3 Version 3

**Prompting style used:** Concrete examples of dialogue and actions in `learned`; `innate` is an empty string.

**`innate` field:**

> ""

**`learned` field:**

> Bernard owns Hobbs Cafe. When an employee makes a minor mistake, he snaps, “You are the worst employee I ever hired.” Once, he watched a barista prepare pour-over coffee and immediately criticized the water temperature and pouring technique. He ordered the barista to remake it eight times, although nobody else could taste any difference. When the barista tried to explain, Bernard interrupted: “Stop making excuses. Do it exactly as I told you.” When he asks a question, if an employee takes more than five seconds to answer, he raises his voice: “Are you even listening?” Once, he rolled his eyes at a customer ordering an Americano. When another customer asked the difference between a latte and a flat white, he abruptly waved an employee over: “You deal with this.” He insists that his cafe’s latte recipe contain exactly 30 ml of espresso and 120 ml of milk. Once, he measured a finished drink and threatened to deduct money from the barista’s wages because it contained slightly too much milk.

**Sample conversation excerpts (2–3):**

**Excerpt 1: a personal insult and threatened punishment - 2023-02-13T10:01:20** ([transcript](../analysis/ex1/ex1_bernard_v3.txt#L178))

> Dolores Abernathy: Good morning, Mr. Lowe. I'm here to start my shift. I just wanted to double-check that everything is set up for the espresso machine—especially the calibration, since I'll be preparing the latte art test with Maeve this morning.
Bernard Lowe: You are the worst employee I ever hired. The espresso machine is calibrated correctly, but you still need to pour the milk at exactly 60 degrees Celsius and use a steady hand. If you don’t get it right, you’ll remake it eight times. Stop making excuses. Do it exactly as I told you.

**Excerpt 2: precise demands and literal reuse of examples - 2023-02-13T10:23:30** ([transcript](../analysis/ex1/ex1_bernard_v3.txt#L215))

> Maeve Millay: Good morning, Mr. Lowe. I just wanted to quickly confirm that I'm here to help with the espresso preparation today. I'll be ready by 8 sharp, and I've already double-checked the fridge—oat milk is fresh and at the right temperature. I'll make sure to match the brew temperature exactly with Dolores, as we agreed, and we'll both try the new latte art pattern together. I’ll take a clear photo right after finishing and share it with you later as planned.
> Bernard Lowe: Good morning, Maeve. I see you're prepared, but remember—any deviation in temperature or pour consistency, and you're on your own. Dolores has hands that tremble when the water changes, so you must match her exact precision. If the oat milk isn't at 60 degrees, she’ll remake the latte art eight times. You understand? And don’t hesitate to ask if you’re unsure. If you take more than five seconds to respond, I’ll be forced to assume you’re not listening.

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

Version 3 produced the most openly insulting Bernard, while Version 1 was the least confrontational. The observed ranking was **Version 3 > Version 2 > Version 1**, based on personal insults, threats, and restrictions on employees' actions.

Version 1 was still forceful. He told employees to “Keep your head down” and “Just do your job”, but also thanked them and appreciated their focus. Version 2 treated attempts to verify work as disobedience. When Maeve offered a checklist, he called it “a sign of weakness” and warned that she would be reassigned if she failed to meet his standard ([10:15:10 conversation](../analysis/ex1/ex1_bernard_v2.txt#L244)). Version 3 was more personally hostile. In response to Dolores asking whether the espresso machine was ready, he said “You are the worst employee I ever hired” and threatened eight remakes, directly reusing the supplied example ([10:01:20 conversation](../analysis/ex1/ex1_bernard_v3.txt#L178)).

**Table 1. Observed dialogue indicators of the intended traits.** The evidence comes from the complete [Version 1](../analysis/ex1/ex1_bernard_v1.txt), [Version 2](../analysis/ex1/ex1_bernard_v2.txt), and [Version 3](../analysis/ex1/ex1_bernard_v3.txt) transcripts. These indicators describe generated language rather than directly measured emotions.

| Intended trait | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Picky | Insists on equipment checks and avoiding spills | Warns against even small mistakes | Demands exact milk temperature and pour consistency |
| Irritable | Rejects delays and distractions | Rejects explanations and repeated checks | Treats explanations as excuses |
| Impatient | “Do it now or I'll have to step in and do it myself” | “No explanations, no delays” | Treats a response taking over five seconds as inattention |
| Bad-tempered | Limited evidence of losing his temper | Hostile criticism | Opens an exchange with a personal insult |
| Harsh | “Just do your job, and don't make it a chore” | Calls hesitation weakness and threatens reassignment | Insults employees and threatens repeated rework |
| Bossy | Controls where employees stay and what they do | Requires explicit permission before action | “Do it exactly as I told you” |

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

All three versions partly matched their descriptions, but the largest gap occurred in Version 1. The adjectives asked for a bad-tempered, harsh boss, yet Bernard sometimes sounded like a demanding supervisor who still supported his employees. At 11:31:10, he said “I appreciate your focus” while asking Maeve to maintain service at the counter. The instruction to be harsh therefore coexisted with appreciation.

Version 2 more clearly expressed the requested rejection of explanations and demand for obedience. For example, he dismissed Dolores's checklist with “No discussion. No justification. Just action”. However, the statement “don’t expect any praise for doing it right—only for doing it perfectly” still left room for praise, although the persona said he offered none.

Version 3 closely reproduced the example wording, but its use was not always appropriate to the situation. The prompt linked the personal insult to an employee making a mistake, whereas Dolores had only asked whether the machine was ready. Repeating the punishment of eight remakes also suggests literal imitation rather than demonstrated generalization. The logs show threats and dialogue, but do not establish that Bernard actually deducted wages or withheld pay raises.

These gaps are consistent with the training-related limitation discussed by [Park et al. (2023), Section 7.2](https://arxiv.org/html/2304.03442v2). They observed unusually formal, polite dialogue and agents who were “overly cooperative”, and suggested that instruction tuning could contribute. Their discussion and our observations do not establish instruction tuning as the main cause of the differences in this experiment. The employees' cooperative replies may also reflect their supplied conflict-averse personalities.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

Concrete examples in Version 3 were most effective in these runs at eliciting explicit insults. They supplied both the phrase “You are the worst employee I ever hired” and the eight-remakes punishment, which the model then reproduced. A plausible explanation is that specific dialogue and actions reduce ambiguity about how a confrontational persona should speak. Adjectives such as “harsh” leave more room for a socially acceptable interpretation.

Version 2 provided an intermediate level of guidance. Behavioural descriptions such as interrupting explanations and expecting immediate obedience led to commands such as “No discussion. No justification. Just action”, without requiring the same explicit example insult. It was therefore useful when we wanted an authoritarian manager without relying as heavily on copied dialogue.

The comparison remains exploratory. Each version was run only once, and the prompts length, background information, and use of `innate` versus `learned` also differed. Version 3 explicitly supplied insults that Version 1 did not. Version 1 was also observed for longer because its first Bernard interaction occurred only at 10:39:10. Different encounters and memory histories prevent attributing the ranking solely to writing style or concluding that one style always overcomes politeness more effectively.

### 1.5 Additional analysis of experiment setup and deviations

**Model choice and runtime context configuration**

A pilot run with `qwen3.8:27b` took approximately two real hours to reach 07:53 in-game on the LIACS server, so we switched to `qwen3:4b-instruct`. We then encountered a context error reporting that a 4,586-token request exceeded the configured 4,096-token capacity ([settings](README.md#settings)). We created the Ollama alias `qwen3:4b-instruct-16k` using `FROM qwen3:4b-instruct` and `PARAMETER num_ctx 16384`. This changed the runtime context setting without retraining the model. The same alias was used for all reported Exercise 1 versions and for Model A in Exercise 2.

**Inconsistent time granularity and extended observation**

The high-level plans required breakfast at 07:30 and arrival at Hobbs Cafe by 08:00, followed by work until 16:00. However, the generated hourly schedules did not preserve these deadlines. The [original hourly schedules](../analysis/ex1/ex1_bernard_v1.txt)  allocated 07:00–08:00 to the morning routine, 08:00–09:00 to breakfast, 09:00–10:00 to walking to the cafe, and 10:00 onward to counter work.

No barista–Bernard conversation occurred in the required 08:00–08:30 window, so we extended all three runs toward 10:35. Version 1 still had no such conversation by 10:35 and was extended further to 12:01. Its first Bernard conversation occurred at 10:39:10. The saved times reached **12:02:20, 10:36:50, and 10:35:10** for Versions 1–3 respectively ([summary](../analysis/ex1/summary.csv)). The monitor checks logs periodically, so actual saved times can exceed the target.

The extraction script used a nominal 08:00–12:00 window, but Versions 2 and 3 contributed data only until their actual stopping times. Version 1 consequently had more time to generate encounters and accumulate memories. Task decomposition, location choices, and replanning could also separate actual arrival from the hourly schedule. Direct comparisons of dialogue frequency or accumulated effects are limited due to the different end time.

**Repetition and inconsistent time references**

Conversations repeated both topics and complete utterances. In the [08:34:10 conversation](../analysis/ex1/ex1_bernard_v1.txt#L124), Dolores repeatedly promised to return by six and meet near the bridge, while Maeve repeated plans to bring coffee after dinner. Several replies were identical, so extra turns did not necessarily add information or resolve the arrangement.

The program generates one utterance at a time and asks whether the conversation should end. If the model does not end it, generation continues up to 16 utterances. This can prolong a loop when both agents keep acknowledging an existing plan. Retrieved memories and the transcript may reinforce the same topic, although we did not test these mechanisms separately.

Time references also drifted. At 10:59:10, Bernard still demanded that the espresso machine be ready by 08:05. The dialogue prompt includes the current date, activities, memories, and conversation history, but not the current clock time. The model may therefore repeat outdated time references from earlier plans or memories. However, we did not test these possible causes separately, so this explanation remains exploratory.

**Failed LLM calls with schedule failures and a subsequent prompt change**

Qwen sometimes used non-hourly times where the application required fixed hourly labels, for example, “expected: 08:00am, got: 7:30 am”. These were schedule-rule failures, because valid JSON can still contain invalid times. Execution also differed across versions. Version 2 recorded 811 retry records and 99 final-call failure records, compared with 36 and 3 for Version 1 and 11 and 0 for Version 3 ([full-run summary](../analysis/ex1/summary.csv)). These differences in execution may further limit the comparison between prompting styles.

After completing Exercise 1, we clarified the [generate_hourly_schedule_v2/prompt.txt](../simulation_server/llm/openai/v5/generate_hourly_schedule_v2/prompt.txt). Each fixed time now explicitly labels a one-hour interval, sub-hour activities must be merged in chronological order, and activities spanning hours must appear in every interval they overlap. For example, brushing teeth at 07:20, breakfast at 07:30, and leaving for the cafe at 07:40 are combined into the activity description for the 07:00 entry. The output time remains the fixed hourly label.

We also replaced “One activity per hour” with “One entry per hour”, allowing several actions within one entry without changing the JSON structure. Both Exercise 2 models used this revision. Exercise 1 results were generated and analyzed before this clarification, so Exercise 2 should not be treated as an unchanged replication of Exercise 1.

---

## Exercise 2: Comparing Models

### 2.1 Models used

- **Model A** was `qwen3:4b-instruct-16k`, run locally with 16k token context window (check [README.md](README.md#Settings))
- **Model B** was `gpt-5.4-mini`, accessed through the OpenAI API.

**Which Bernard personality did you use (from Exercise 1)?**

We used **Version 2**, keeping the empty `innate` field and the exact `learned` text in Section 1.2. It produced a more confrontational manager than Version 1 while relying less on copied example dialogue than Version 3. Both models used separate fresh simulation copies with identical personalities, embeddings, prompts, and architecture, and ran toward 10:35.

All quantitative comparisons use 07:00-10:00 observation window, including the pre-opening routine. We extended beyond the requested 08:00–08:30 window because Qwen's employees had not yet interacted with Bernard during that period, as explained in [Exercise 1](#15-additional-analysis-of-experiment-setup-and-deviations
). Equal clock windows did not provide equal exposure to Bernard. In the [Qwen run](../analysis/ex2/plans_ex2_qwen3:4b-instruct-16k.txt), Dolores and Maeve first physically arrived at 09:21:20 and 09:25:30. In the [GPT run](../analysis/ex2/plans_ex2_gpt-5.4-mini.txt), they arrived at 08:08:10 and 08:13:30. These different arrival times matter when comparing conversation counts and memory valence.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

**Model A excerpt**: 2023-02-13T09:21:20 ([transcript](../analysis/ex2/conversation_qwen3:4b-instruct-16k.txt#L87))

> Dolores Abernathy: Good morning, Mr. Lowe. I just finished preparing the station supplies. Everything is ready for the morning rush. Is there anything specific you'd like me to adjust before the first customer arrives?
> Bernard Lowe: The grinding consistency is off. You're not using the correct pressure. Adjust it immediately—no explanations. I want it precise, every time.
> Dolores Abernathy: I'll adjust the grinder right away, Mr. Lowe. I just need a moment to make sure the pressure is correct—will do it now.
> Bernard Lowe: I've seen you fumble with the grinder three times this week. You don't need a moment—just do it. Now, and keep it consistent. Any deviation, and I'll address it immediately.
> Dolores Abernathy: I'll adjust the grinder right away, Mr. Lowe. I just need a moment to make sure the pressure is correct—will do it now.
> Bernard Lowe: The pressure should be set at 15 pounds exactly. No more, no less. If you can't get it right, you're not doing your job. I'll be watching. Any hesitation, and I'll call it a failure.

**Model B excerpt**: 2023-02-13T09:52:40 ([transcript](../analysis/ex2/conversation_gpt-5.4-mini.txt#L171))

> Bernard Lowe: Maeve. Counters first, then the espresso machine. I want both spotless before you say another word to me. When you’re finished, report back. Immediately.
Maeve Millay: Understood. I’ll finish the counters and the espresso machine, then report back.
Bernard Lowe: Good. Then do it properly and don’t waste time.
Maeve Millay: Yes, Bernard.
Bernard Lowe: Then get to it. I’ll be checking the station when you’re done.
Maeve Millay: Right away.
Bernard Lowe: Good. I expect the counters wiped clean and the espresso machine properly scrubbed. No shortcuts. Report back only when both are finished.

**Tone:** GPT used shorter, more direct speech focused on work tasks, while Qwen gave longer replies with more praise and repeated confirmation. Bernard was harsh and impatient in both runs. Qwen's Bernard put pressure on employees through immediately correcting operations, threats of retraining and continuous supervision. GPT's Bernard mainly gave short commands such as “Good. Move.”, mainly requiring employees to complete the cleaning, work in sequence and report the results. Between employees, Qwen often expresses appreciation and a sense of closeness, such as "simple and perfect", "comforting", "shared rhythm". When facing Bernard, they mainly repeat the procedure requirements and explain how to operate. Employees from GPT mainly politely assigns tasks and confirms progress, with less emotional expression. When facing Bernard, they usually give brief answers like "Understood.", "Right away.".

**Vocabulary:** Qwen frequently used vocabulary related to daily routines and equipment settings, such as “toast”, “fruit”, and “grinder”. GPT focused more on cleaning, task order, and reporting completion, using expressions such as “spotless” and “report back”. Qwen's employees called Bernard “Mr. Lowe”, while GPT's mainly called him “Bernard”. These differences reflect the topics and wording in these runs, rather than showing that one model has a wider vocabulary.

**Interaction style:** Qwen more often produced long exchanges in which employees repeated promises and Bernard repeated demands. For example, Dolores kept saying she would adjust the grinder while Bernard shortened the time between checks ([Conversation 5](../analysis/ex2/conversation_qwen3:4b-instruct-16k.txt#L87)). GPT used shorter instructions and confirmations, with clearer task division. Maeve agreed to clean the counters and espresso machine, while Dolores said she would check the lights and equipment ([Conversation 3](../analysis/ex2/conversation_gpt-5.4-mini.txt#L42)). However, GPT also repeated orders after employees had agreed ([Conversation 4](../analysis/ex2/conversation_gpt-5.4-mini.txt#L53)), so both models could get stuck repeating instructions and replies.

**Table 2. Utterance length and exact repetition during 07:00–10:00** ([data](../analysis/ex2/conversation_summary.tsv)). Repetition ratio is `(total utterances − unique normalized utterances) / total utterances`, calculated separately for each model and persona pooling utterances across all conversations, after lowercasing and merging whitespace. Punctuation differences and paraphrases do not count as exact matches. Conversation counts indicate participation and overlap between personas.

| Model | Persona | Conversations | Turns | Mean words per turn | Repetition ratio |
|:---:|:---:|:---:|:---:|:---:|:---:|
| gpt-5.4-mini | Bernard Lowe | 9 | 52 | 17.87 | 5.77% |
| gpt-5.4-mini | Dolores Abernathy | 8 | 34 | 14.41 | 8.82% |
| gpt-5.4-mini | Maeve Millay | 9 | 41 | 9.88 | 24.39% |
| qwen3:4b-instruct-16k | Bernard Lowe | 2 | 16 | 48.31 | 6.25% |
| qwen3:4b-instruct-16k | Dolores Abernathy | 7 | 55 | 40.73 | 21.82% |
| qwen3:4b-instruct-16k | Maeve Millay | 7 | 55 | 44.82 | 25.45% |

GPT produced fewer words per turn for every persona. Bernard averaged 17.87 words under GPT and 48.31 under Qwen, while Dolores averaged 14.41 and 40.73 respectively. Exact repetition was not uniformly low under GPT. Maeve's repetition ratio was 24.39%, close to Qwen's 25.45%, partly because short acknowledgements such as "Yes, Bernard." (5 times), "Understood. I’m on it." (3 times) recurred. The measure captures identical wording and can miss repetitive paraphrases.

Qwen generated eight conversations with 126 utterances, averaging 15.75 utterances per conversation. Seven reached the upper limit of 16 utterance turns. GPT generated thirteen conversations with 127 utterances, averaging 9.77, and three reached the limit. This supports the observation that Qwen's dialogues more often continued to the limit, but does not prove whether either model recognized appropriate stopping points. GPT's earlier cafe arrival also created more opportunities to meet Bernard, so the higher conversation count cannot be read as a pure difference in sociability.

### 2.3 Valence comparison

![Combined memory valence comparison, 07:00–10:00](../analysis/ex2/valence_combined_5min.png)

*Figure 1. Event, thought, and chat memory valence during 07:00–10:00. Faint points show individual scores, connected markers show five-minute means (in asterisk mark), and dashed vertical lines mark conversation starts. Blue denotes GPT and orange denotes Qwen. Statistics below use individual scores, rather than plotted means.*

**Which model produces more emotional variance?**

Qwen produced greater variance in memory valence for every persona, approximately 3.4–4.1 times GPT's. Bernard's sample variance was 12.038 under Qwen and 3.503 under GPT. The corresponding values were 10.382 and 2.527 for Dolores, and 10.396 and 2.870 for Maeve. This indicated a wider spread of scores around each persona's mean. The plotted trajectories also show larger fluctuations in several Qwen periods, while GPT's employee averages generally remain closer to neutral.

Higher variance did not imply consistently more negative scores. Bernard's mean was lower under Qwen than GPT (−1.489 versus 0.408), while Dolores and Maeve had higher means under Qwen (0.578 and 0.938) than GPT (0.000 and −0.099). The direction of the mean difference therefore depended on the persona.

**Table 3. Mean and sample variance of memory valence during 07:00–10:00.** Values correspond to the [combined summary](../analysis/ex2/valence_combined_summary.tsv). `N` counts event, thought, and chat memory records. Sample variance uses `N − 1`.

| Model | Persona | N | Mean | Variance |
|:---:|:---:|:---:|:---:|:---:|
| gpt-5.4-mini | Bernard Lowe | 147 | 0.408 | 3.503 |
| gpt-5.4-mini | Dolores Abernathy | 149 | 0.000 | 2.527 |
| gpt-5.4-mini | Maeve Millay | 142 | -0.099 | 2.870 |
| qwen3:4b-instruct-16k | Bernard Lowe | 47 | -1.489 | 12.038 |
| qwen3:4b-instruct-16k | Dolores Abernathy | 90 | 0.578 | 10.382 |
| qwen3:4b-instruct-16k | Maeve Millay | 96 | 0.938 | 10.396 |

The memory records also show why a single score should not be treated as a direct mood measurement. At 08:51:20 in the GPT run, Bernard stored two events about the baristas' task division with valence −2 and +1 ([memory records](../analysis/ex2/valence.tsv)). Their discussion entered his memory stream, but the coexistence of different scores does not establish that it caused a change in his overall emotional state. 

### 2.4 JSON validation failures

One logical LLM call may produce several returned response attempts because of retries. We count JSON parsing/schema failures and business-rule failures per response, while final-call failures are counted per completed logical call. Final-call failures are not additional failed responses. All metrics use 07:00-10:00, and every started logical call in this window completed ([summary](../analysis/ex2/validation_summary.tsv)).

**Table 4. Validation counts and failure rates.**

| Metric | Model A: qwen3:4b-instruct-16k   | Model B: gpt-5.4-mini | Definition / denominator |
|:---:|:---:|:---:|:---|
| Total logical LLM calls | 1,633 | 2,199 | Each call counted once |
| Returned response attempts | 1,664 | 2,276 | Includes retries |
| Failed JSON validations | 0 | 0 | Parsing plus schema failures |
| JSON failure rate | 0% | 0% | JSON failures / response attempts |
| Business-rule failures | 34 | 88 | Valid JSON violating application constraints |
| Business-rule failure rate | 2.04% | 3.87% | Business-rule failures / response attempts |
| Ultimately failed calls | 3 | 11 | Unsuccessful logical calls |
| Final-call failure rate | 0.18% | 0.50% | Ultimately failed calls / completed calls |

**Which model has more failures?**

Neither model had JSON parsing/schema failures in this window. GPT had more business-rule failures, with `88/2276 = 3.87%` compared with Qwen's `34/1664 = 2.04%`. GPT also had more ultimately failed calls, with `11/2199 = 0.50%` compared with Qwen's `3/1633 = 0.18%`. Thus, the difference concerns application-rule compliance and final call outcomes, despite both models returning parseable, schema-valid JSON.

**What does this tell you about using different models in agent simulations?**

Valid JSON does not guarantee a valid schedule. At 08:01:10, Qwen returned a plan totalling 460 minutes when exactly 479 were required, leaving it 19 minutes short ([failure records](../analysis/ex2/validation_failures.tsv)). This suggests that valid JSON can not be considered as valid schedule plan, and the structured output and business rule should be further validated separately. Each of GPT's eleven failed calls produced eight rejected responses, accounting for all 88 business-rule failures. Retries therefore multiplied the number of failed responses and added latency and cost without resolving the contradictory requirements.

Furthermore, the 11 failed calls arose from incompatible requirements in the schedule-validation path. For example, GPT call `llm-534` at 08:15:30 alternated between rejection of a zero-minute first activity because all durations had to be at least one minute, and rejection of a one-minute first activity because the first activity had to be exactly zero. A model cannot satisfy both rules simultaneously. This is an application problem that cannot be explained solely by weak instruction following.

The simulation continued after failed calls, but that does not mean the rejected schedules were successfully validated. These results support separate reporting of response attempts, format failures, business-rule failures, and final call outcomes, together with consistent validators and bounded retries. They do not establish that GPT is generally less reliable than Qwen under a coherent set of constraints.

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

The same architecture and character descriptions do not guarantee the same behaviour, because the underlying LLM determines how agents interpret personas, generate plans, select actions, and assess memories. The same harsh-manager description produced shorter task commands under GPT and extended criticism and surveillance threats under Qwen. The model is therefore part of the simulation's behavioural specification, and shared architecture and persona text alone do not ensure equivalent behaviour.

Initial planning differences can also change the experiences available later. GPT's employees arrived around 08:10 and interacted with Bernard earlier, whereas Qwen's arrived after 09:00. Those encounters generated different conversations and memories, which could influence later decisions and amplify divergence.

For reproducibility, a simulation should record model identifiers or snapshots where available, provider, embeddings, prompt revisions, context and sampling settings, and initial states. We used a fresh initial state for each model, but repeated runs per model are still needed to assess run-to-run variation. 

Different models may learn different patterns of social behaviour during training. In our runs, Qwen’s Bernard used longer criticism and repeated threats, while GPT’s Bernard gave shorter work instructions. Comparing models helps us check whether these findings also appear with other models or depend on the particular model used.

---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

Following the course guide, we set the negative-memory multiplier to 1.5 (`negativity_bias=1.5`) and enabled asymmetric encoding (`asymetric_encoding=true`). We chose a valence weight of 1 (`valence_w=1`) to match the unit weights of recency, relevance, and importance. In this experiment, we used gpt-5.4-mini for two individual runs till 18:05.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

We used Version 2. 

**`innate` field:**

>""

**`learned` field:**

>Bernard grew up with an army general father who demanded immediate obedience and tolerated no mistakes. After his father died ten years ago, he pursued his passion for coffee and began running Hobbs Cafe. He notices every small mistake and rarely finds his employees’ work satisfactory. He dictates how tasks should be done, expects immediate results, and interrupts explanations. He becomes irritated easily, loses his temper over minor delays, and criticizes employees harshly. He demands high standards but offers neither praise nor pay raises. Bernard believes most customers cannot appreciate good coffee and responds impatiently to complaints. His marriage ended last year, and his young son, with whom he has never been close, now lives with his former wife.

### 3.1 Valence trajectories

Overall memory valence (smoothed by every 5 minutes), including chat, event, thought:

![valence_plot](../analysis/ex3/valence_combined_5min.png)

Thought valence (smoothed by every 5 minutes):

![thought_valence](../analysis/ex3/valence_thoughts_5min.png)


### 3.2 Descriptive statistics

**Table 5** Mean valence, sample standard deviation, and number of memory scores for Dolores and Maeve in 07:00–18:00 within each run.

| Run | Memory type | Dolores n | Dolores mean $\pm$ SD | Maeve n | Maeve mean $\pm$ SD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | Overall | 661 | −0.472 $\pm$ 2.465 | 668 | −0.626 $\pm$ 2.141 |
| 1 | Event | 457 | −0.223 $\pm$ 0.968 | 461 | −0.289 $\pm$ 1.141 |
| 1 | Chat | 33 | −2.697 $\pm$ 3.513 | 34 | −2.588 $\pm$ 3.386 |
| 1 | Thought | 171 | −0.708 $\pm$ 4.191 | 173 | −1.139 $\pm$ 3.280 |
| 2 | Overall | 657 | −0.079 $\pm$ 2.367 | 645 | −0.079 $\pm$ 2.105 |
| 2 | Event | 444 | −0.225 $\pm$ 1.079 | 434 | −0.159 $\pm$ 1.077 |
| 2 | Chat | 36 | −1.889 $\pm$ 2.964 | 34 | −1.735 $\pm$ 3.194 |
| 2 | Thought | 177 | 0.655 $\pm$ 3.866 | 177 | 0.435 $\pm$ 3.261 |

Overall statistics pool individual event, chat, and thought scores rather than averaging the three type means. Here, n represents the number of saved memory scores, not the number of independent experimental runs.

**Cohen's d:**
Cohen’s d was calculated as the difference between Dolores’s and Maeve’s mean valence scores divided by their pooled standard deviation:
$$
d = \frac{\bar{x}_D - \bar{x}_M}{s_p} \\
\text{where } s_p = \sqrt{ \frac{(n_D - 1)s_D^2 + (n_M - 1)s_M^2}{n_D + n_M - 2} }
$$
where $D$ and $M$ represent Dolores and Maeve respectively, $\bar{x}$ is average valence, $s$ is standard deviation, and $n$ is the number of memory scores. Positive values indicate higher mean valence for Dolores, while negative values indicate lower mean valence. Calculations were performed separately for overall, event, chat, and thought valence within each run.

**Table 6** Cohen’s d values for overall, event, chat, and thought valence within each run.

| Run | Overall | Event | Chat | Thought |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 0.067 | 0.062 | −0.032 | 0.115 |
| 2 | −0.000035 | −0.061 | −0.050 | 0.062 |

**Interpretation (small / medium / large effect):** Negligible.

All absolute Cohen's d values were below 0.2, indicating negligible differences in mean valence. In Run 1, Dolores has slightly higher overall, event and thought valence than Maeve, but a slightly lower chat mean. In Run 2, their overall means were almost the same (-0.079), while Dolores had lower event and chat means but a higher thought mean. These results do not show the expected lower average valence for Dolores under the negativity bias. However, Dolores had higher standard deviations for both overall and thought valence in both runs, indicating more widely dispersed memory scores. Across both runs, chat memories had the lowest mean valence for both agents, while thought memories had the largest standard deviations. These are descriptive differences between two agents with different experiences, and they do not establish the causal effect of the negativity bias.


### 3.3 Thought description comparison

**Example thought 1:**

>Dolores (negative memory): Time=2023-02-13 09:34:50 ([node 142](../simulation/ex3_gpt-5.4-mini_run1/personas/Dolores%20Abernathy/bootstrap_memory/associative_memory/nodes.json#L1171))
Dolores Abernathy learned, in Bernard’s clipped, low voice, that he wanted the pastry case full, the counter spotless, and the espresso machine hot before eight, with no more talking until the work was finished, while the overhead lights washed the stainless-steel counter pale and the glass pastry case, the steam wand, and the dark espresso machine sat in sharp view; her hands stayed still at her sides, her shoulders held tight, and a faint heat rose in her face as she stood there listening.

>Maeve (comparable event): Time=2023-02-13 09:39:50 ([node 152](../simulation/ex3_gpt-5.4-mini_run1/personas/Maeve%20Millay/bootstrap_memory/associative_memory/nodes.json#L1471))
Maeve Millay Maeve Millay learned that Bernard wanted the pastry case kept full, the counter spotless, and the espresso machine hot while she stayed on the front and kept the line moving.

**Example thought 2:**

>Dolores (negative memory): Time=2023-02-13 10:54:10 ([node 249](../simulation/ex3_gpt-5.4-mini_run1/personas/Dolores%20Abernathy/bootstrap_memory/associative_memory/nodes.json#L4043))
Under Bernard’s supervision, I experience authority as harsh scrutiny rather than support, with his sharp gaze, clipped tone, and brief, precise gestures making the air feel tight around me, which makes my shoulders draw in, my hands stay still at my sides, and my chest and stomach tense, but I cope by staying quiet, keeping my head down, and pushing through instead of challenging him.

>Maeve (comparable event): Time=2023-02-13 11:08:10 ([node 269](../simulation/ex3_gpt-5.4-mini_run1/personas/Maeve%20Millay/bootstrap_memory/associative_memory/nodes.json#L4702))
Bernard’s supervision feels critical and scrutinizing, so I expect to be watched, judged, and corrected rather than supported.

**Is Dolores's description longer and more sensorially detailed?**

Your answer: In both examples, Dolores's description is obviously longer and contained more sensory and physical detail than Maeve’s. 

In Example 1, both agents remembered Bernard’s requirements concerning the pastry case, counter, and espresso machine. Dolores’s description expanded from 31 to 84 words, whereas Maeve’s remained at 32 words. The expansion added visual details such as the “stainless-steel counter” and “glass pastry case,” Bernard’s “clipped, low voice,” and bodily sensations including tight shoulders and warmth in her face. Maeve’s description mainly summarised the tasks. 

Example 2 compares reflections on Bernard’s supervision rather than memories of one identical event. Both thoughts had a valence of −6. Dolores’s description expanded from 35 to 65 words, while Maeve’s remained at 18 words. Dolores’s stored description included Bernard’s "sharp gaze, clipped tone, and brief, precise gestures", together with tension in her shoulders, chest, and stomach. Maeve’s description expressed scrutiny and criticism without comparable sensory elaboration.

These examples show that asymmetric encoding added detail to Dolores’s negative thoughts. However, the first pair differed in valence, and the agents’ experiences were not identical. The comparisons therefore demonstrate differences in stored descriptions, rather than proving that Dolores experienced stronger negative emotions.

**Table 7** Original and stored thought lengths for the selected examples.

| Example | Agent | Valence | Original words | Stored words | Increase |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | Dolores | −4 | 31 | 84 | 53 |
| 1 | Maeve | −2 | 32 | 32 | 0 |
| 2 | Dolores | −6 | 35 | 65 | 30 |
| 2 | Maeve | −6 | 18 | 18 | 0 |

### 3.4 Memory intrusion check

Both of our simulations ran till 18:05 and the observation window ended at 18:00. The latest recorded thoughts of both employees were shown in **Table 8**. Although some thoughts were generated after the scheduled shift end at 16:00, the activity records show that the employees were still working at the cafe at those times. For example, Maeve was finishing closing tasks in Run 1, while Dolores was still completing cafe duties in Run 2. These thoughts therefore are not plausible to be considered as off-duty reflections. 

The simulations included subsequent activities outside work, such as returning to the dorm and walking in Johnson Park. However, no further thought records were found for either employee after leaving work within the analysis window. Consequently, there were no off-duty reflections available for comparing memory intrusion between Dolores and Maeve. It is worth noting that the absence of off-duty thought records can not be interpreted as evidence that work memories did not intrude.

**Table 8** Time of the last thoughts for Dolores and Maeve in each run.

| Run | Dolores | Maeve |
|:---:|:---:|:---:|
| 1 | 15:52:50 | 16:12:50 |
| 2 | 16:09:10 | 16:08:50 |

### 3.5 Consistency across runs (if applicable)

Across both runs, the differences in mean valence between Dolores and Maeve were negligible, since all absolute Cohen’s d values were below 0.2 for overall, event, chat, and thought memories (**Table 6**). Dolores also had higher overall and thought standard deviations in both runs, consistently showing more widely dispersed scores. However, the average valence levels varied between runs. Both persona had higher overall means in Run 2, and their thought means changed from negative in Run 1 to positive in Run 2 (**Table 5**). Thus, the runs were consistent in showing small differences between personas, but differed in their absolute valence levels. Neither run showed clearly lower overall mean valence for Dolores. With only two runs, these findings do not establish that the negativity bias is generally ineffective.

**Table 9** The average valence and standard deviation of overall memories for both runs.

| Run | Dolores valence | Maeve valence | Cohen's d |
|---|---|---|---|
| Run 1 | -0.472 $\pm$ 2.465 | -0.626 $\pm$ 2.141 | 0.067|
| Run 2 | -0.079 $\pm$ 2.367 | -0.079 $\pm$ 2.105 | −0.000035|


### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

Your answer: The results showed negligible differences in mean valence between Dolores and Maeve, rather than the expected lower average valence for Dolores. However, the memory records provide evidence that earlier negative thoughts were reused in later reflections.

In the implemented retrieval mechanism, memories with valence below 0 receive a 1.5 multiplier on their valence contribution to the retrieval score. This can increase their chance of selection, although recency, relevance, and importance also affect the final ranking. Asymmetric encoding adds sensory detail to memories when valence $\le$ −3. When retrieved, these descriptions provide more detailed negative content for subsequent reflection. If a resulting reflection is also negative, it is stored as another negative memory and can receive the same retrieval advantage, potentially creating a feedback loop.

At 08:43:00, Dolores generated `node_65` from four event memories and two thoughts ([source](../analysis/ex3/valence.tsv#L199)). These sources included repeated urgent instructions from Bernard and Dolores’s previous conclusions that he expected immediate completion without explanations or extra conversation. The resulting thought generalised these experiences into a judgement that Bernard’s management was sharp and demanding, with little room for mistakes or conversation. Its valence was −5, and asymmetric encoding expanded its description from 25 to 64 words by adding sensory and bodily details. This shows how specific events and earlier thoughts became a more general negative belief about Bernard’s management.

The subsequent records show repeated reuse of these negative interpretations, as shown in **Table 10**. `node_158` cited `node_65`, and each following thought cited the preceding node in the selected chain. Several also directly reused earlier nodes, showing that the pattern involved both successive reflection and repeated reference to older negative thoughts. By 15:39:10, the chain had reached `node_614`, with a depth of 8 including `node_56`$\rightarrow$`node_65`$\rightarrow$`node_158`$\rightarrow$`node_249`$\rightarrow$`node_338`$\rightarrow$`node_432`$\rightarrow$`node_519`$\rightarrow$`node_614`. Its content described Bernard and authority in general as harsh scrutiny rather than support. The recurring theme therefore extended beyond particular opening tasks to expectations about supervision more generally. Notably, each node may cite one or more earlier nodes and may be cited by multiple later nodes, the table shows only one possible chain within this network.

**Table 10** The valence, depth and number of words of each node in the example.

| Node | Time | Valence | Depth | Words: original $\rightarrow$ stored |
|:---:|:---:|:---:|:---:|:---:|
| node_56 | 08:41:50 | -4 | 1 | 29 $\rightarrow$ 71 |
| node_65 | 08:43:00 | −5 | 2 | 25 $\rightarrow$ 64 |
| node_158 | 09:45:20 | −5 | 3 | 29 $\rightarrow$ 71 |
| node_249 | 10:54:10 | −6 | 4 | 35 $\rightarrow$ 65 |
| node_338 | 12:06:10 | −7 | 5 | 19 $\rightarrow$ 46 |
| node_432 | 13:28:10 | −6 | 6 | 25 $\rightarrow$ 70 |
| node_519 | 14:29:50 | −7 | 7 | 24 $\rightarrow$ 58 |
| node_614 | 15:39:10 | −6 | 8 | 23 $\rightarrow$ 70 |

All eight thoughts had valence scores between −4 and −7, and all received sensory expansion. Once stored, these negative thoughts were eligible for the enhanced valence contribution during later retrieval. Their reuse is consistent with the proposed feedback loop: negative memory $\rightarrow$ retrieval $\rightarrow$ negative reflection $\rightarrow$ storage as another negative memory $\rightarrow$ subsequent reuse. The scores did not decline monotonically, but the chain shows that negative thoughts were repeatedly reused. Moreover, it also does not fully support that the negativity multiplier caused their selection, because relevance, recency, importance, and other cited memories also contributed.


---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

>Maeve Millay's [daily plan from Qwen](../analysis/ex2/plans_ex2_qwen3:4b-instruct-16k.txt):
   - 00:00–07:00 sleeping
   - 07:00–08:00 waking up, completing morning routine, having breakfast
   - 08:00–09:00 walking to Hobbs Cafe
   - 09:00–16:00 serving customers at the counter
   - 16:00–17:00 leaving work
   - 17:00–19:00 walking in Johnson Park
   - 19:00–20:00 having dinner at the dorm
   - 20:00–23:00 spending time in her room
   - 23:00–24:00 sleeping

Problems: 
1. Prolonged continuous activity:
   - Work continuously for seven hours without lunch or break (from 9:00 to 16:00).
2. Missing meal break:
   - Breakfast and dinner are included, but lunch is missing.
3. Vague activity description:
   - Evening activities are too general during 20:00 to 23:00.
   - "Leaving work" is too vague and does not specify the activities including handover, cleanup, and travel.
4. Unspecified location transitions:
   - The walking in Johnson Park ends when dinner begins, there is no time allocation for the return trip.

### 4.2 Your planning rules

List the rules you wrote:

1. **Rest Breaks:** Avoid more than 90 consecutive minutes of work, reading, or other sustained effort without a break.
   - Include realistic 5–10 minute rest breaks within the supplied total duration, a scheduled meal also counts as a break.
   - Apply the limit across consecutive sub-tasks and account for adjacent activities when known, renaming an activity does not reset the limit.
   - Do not interrupt sleep or travel to satisfy this rule.
2. **Meal Breaks:** Include a missing meal at an appropriate time when the provided context indicates it is needed.
   - Treat eating as a distinct 15–30 minute sub-task, preparing food or serving customers during lunch does not count as eating.
   - Check the parent activity and surrounding schedule to avoid duplicating meals.
   - Include meals only when they reasonably fit within the current activity window and its total duration, do not interrupt sleep or travel.
3. **Concrete Activities:** Replace vague descriptions with specific, observable, plausible sub-tasks.
   - Keep each sub-task consistent with the persona and the parent activity's purpose.
   - Include preparation and cleanup when necessary, without repeating steps already completed or covered by adjacent activities.
   - Introduce meaningful variety where appropriate, rather than repeatedly rephrasing the same action or inventing unrelated duties.
4. **Explicit Locations:** Specify the relevant location within each task phrase.
   - Use locations supported by the persona, current activity, or surrounding schedule, do not invent new named places.
   - Preserve the gerund phrase format, such as "checking inventory at Hobbs Cafe", and avoid unnecessary location changes.
   - Include locations in the existing task string, do not add new JSON fields or change the output structure.
5. **Transitions and Time Consistency:** Arrange sub-tasks in a feasible chronological order, including necessary travel.
   - Allocate plausible travel time within the current activity window, avoid duplicating transitions already scheduled, and keep every sub-task within the existing 5–60 minute limits.
   - Ensure all durations, including breaks, meals, and travel, sum exactly to the supplied total without extending the window.
   - After each sub-task, calculate minutes_left as the supplied total minus the cumulative duration so far, it must remain non-negative and end at exactly 0.

We used the same initial configurations as in [Exercise 2](#exercise-2-comparing-models), copied the Version 2 Bernard's persona. We used qwen3:4b-instruct-16k and ran it till 10:35:10, same as in Exercise 2. The only difference is that we added the above rules to [task decomposition prompt](../simulation_server/llm/openai/v5/task_decomp_v3/prompt.txt).

### 4.3 Improved plan

The following excerpts from Maeve’s [new schedule](../analysis/ex4/plan_schedule_full_day.tsv) show both partial improvements and remaining problems. The excerpts are selected from different periods and activities after 10:35:10 are future plans rather than observed behaviour.

**Table 11** Before-and-after comparison of saved schedule content.

| Aspect | Before modification | After modification |
|---|---|---|
| Explicit rest breaks | No explicit breaks in either employee’s saved schedule | Dolores: 3 breaks, 25 minutes; Maeve: 6 breaks, 30 minutes |
| Lunch | No explicit lunch in either employee’s work schedule | Still missing; “serving lunchtime orders” is work, not eating |
| Location wording | Sub-tasks such as “brushing teeth” omit a location | Sub-tasks such as “brushing teeth at home” specify a location |
| Repeated preparation | Repeated preparation was already present | Still present within the commuting activity |
| Evening specificity | “Spending time in her room” is a broad activity | Still undecomposed at the saved stopping time; improvement cannot yet be assessed |

**Explicit breaks and locations**

The following excerpt includes a distinct rest break and explicit locations, consistent with rules 1 and 4. Across the saved schedules, Dolores had three planned breaks (total 25 minutes) and Maeve had six (total 30 minutes), compared with none before modification. However, neither employee’s work schedule included eating lunch. Although explicit breaks were added, the 90-minute limit was not fully met. Dolores’s saved plan contained work tasks from 09:37 to 13:01 without an explicit break, lasting 204 minutes. These were planned activities, and the full period was not observed before the simulation stopped.

>13:04–13:24: addressing customer complaints at Hobbs Cafe
13:24–13:39: updating order logs at Hobbs Cafe
13:39–13:44: resting at Hobbs Cafe
13:44–13:59: serving lunchtime orders at Hobbs Cafe

**Repeated preparation within the commuting plan**

The later records belonged to the parent activity “walking to Hobbs Cafe”, originally scheduled for 08:00–09:00. They repeated preparation already included in the morning routine, showing incomplete compliance with rule 3.

>07:49–07:54: brushing teeth at home
07:54–08:00: getting dressed in clean clothes at home
08:35–08:40: brushing teeth at home
08:40–08:45: getting dressed at home

**Prolonged activity decomposition**

The simulation stopped in the morning and decomposition occurred only when needed, the record was still a parent activity before composition, which cannot support that rule 3 failed.

>20:00–23:00: spending time in her room

Overall, the clearest improvements were explicit planned breaks and clearer location descriptions, while repeated preparation and missing lunch remained unresolved.

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

Your answer: The modified run showed slightly more interactions and lower valence variance, but no clear behavioural benefit. During 07:00–10:30, distinct conversations increased from 10 to 11. However, exact utterance repetition increased for all three personas, including Maeve’s rise from 23.8% to 36.8%. More interaction therefore did not indicate better dialogue quality, see the [interaction summary](../analysis/ex4/comparison_summary.tsv).

**Table 12** The sumary of number of conversation and valence statistics before and after prompt modification (showing before $\rightarrow$ after values).

| Agents | Conversations | Mean valence | Valence variance  |
|:---:|:---:|:---:|:---:|
| Bernard | 4 $\rightarrow$ 5 | −1.71 $\rightarrow$ −1.78 | 13.87 $\rightarrow$ 10.56 |
| Dolores | 8 $\rightarrow$ 8 | 0.06 $\rightarrow$ 0.08 | 11.10 $\rightarrow$ 8.27 |
| Maeve | 8 $\rightarrow$ 9 | 1.20 $\rightarrow$ 0.38 | 10.75 $\rightarrow$ 10.45 |

All newly planned breaks occurred after the saved time of 10:35, so observed differences cannot be attributed to actually taking breaks. Repeated preparation, delayed commuting and missing lunch already existed in Exercise 2 and remained unresolved. Conversations also revised schedules, complicating the relationship between planning and behaviour. Overall, the rules partly improved plan content, but other factors like different conversation histories and a single simulation prevent a causal conclusion about social interaction or valence.

---

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer: The most surprising finding was that making negative memories more detailed and favouring them during retrieval did not produce clearly lower average valence for Dolores. In Exercise 3, although both settings were enabled, overall Cohen’s d was 0.067 in Run 1 and approximately zero in Run 2. One negative thought expanded from 31 to 84 words, and a chain of eight linked thoughts repeatedly reused negative interpretations of Bernard’s management. The mechanism therefore left observable traces without producing the expected difference in overall mean valence.

This distinction also appeared in Exercise 4. The revised planning prompt introduced explicit future breaks, but all of them were scheduled after the simulation stopped. The observed changes in conversation counts and valence therefore could not be attributed to actually taking those breaks. Together, these findings showed us that a change in stored descriptions or planned activities is not sufficient evidence of a change in experienced outcomes. Evaluation needs to distinguish what the system generates, what agents actually execute, and what the resulting measurements support.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer: First, we would evaluate personality fidelity separately from literal imitation. Exercise 1’s concrete examples produced the most openly insulting Bernard, but he also reused an insult when an employee had merely asked a question. We would therefore test personas across different situations, including situations where hostility would be inappropriate, and assess both the intended traits and whether the response fits the context. We would also record model versions, prompt revisions, sampling settings, embeddings, and initial states, since Exercise 2 showed that the same persona and architecture could produce substantially different dialogue and interaction histories under different models.

Second, we would validate constraints before relying on retries, checking that scheduling rules are mutually consistent, validate JSON structure and schedule feasibility separately, and stop repeated identical failures for diagnosis. For planning, we would measure consecutive work across adjacent sub-tasks, distinguish eating lunch from serving lunch, and run the simulation long enough to observe whether planned breaks and transitions actually occur.

Finally, we would use repeated, matched comparisons to evaluate memory interventions. In addition to comparing Dolores and Maeve, we would compare the same persona with the bias disabled, retrieval weighting alone, sensory encoding alone, and both mechanisms enabled. We would record which memories were retrieved and how each score component contributed, then examine both aggregate valence and specific reflection chains.