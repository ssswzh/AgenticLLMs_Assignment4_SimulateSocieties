# Case Study 4: Answer Template

**Student name(s):** Siwen Zhang

**Student number(s):** s4683226

**Date:** Dec 1, 2026

**Models used:** Model A: qwen3:4b-instruct (see [README.md](README.md#Settings) for details) | Model B: gpt-5.4-mini

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used** (e.g., adjectives only, full sentences, concrete examples):

**`innate` field:** ***use adjectives***

> picky, irritable, impatient, bad-tempered, harsh, bossy

**`learned` field:** ***leave blank***

>

**Sample conversation excerpts (2–3):**

>2023-02-13T10:59:10+00:00
Participants: Bernard Lowe, Dolores Abernathy
Source: ex1_bernard_v1/_state/movement/1441.json
Bernard Lowe: Dolores, the espresso machine needs to be ready by 8:05. You're setting up the beans, but you're not checking if the machine is powered and calibrated. Do it now or I'll have to step in and do it myself.
Dolores Abernathy: Yes, sir. I'm checking the machine right now and will make sure it's powered and calibrated before 8:05. I'll let you know when it's ready.
Bernard Lowe: Good. Keep an eye on the water level too—last week we had a spill because the reservoir was low. I don't want to see that happen again.
Dolores Abernathy: Yes, sir. I'll keep an eye on the water level and double-check everything before 8:05. Thanks for the reminder.
Bernard Lowe: Dolores, I saw you rush to the back of the station just now. The supplies were already checked and the kitchen sink was unused. You don't need to go there unnecessarily. Keep your focus on the counter—your job is to serve customers, not to run around like you're chasing something.

### 1.2 Version 2

**Prompting style used:**

**`innate` field:** ***leave blank***

>

**`learned` field:** ***use full sentences***

>Bernard grew up with an army general father who demanded immediate obedience and tolerated no mistakes. After his father died ten years ago, he pursued his passion for coffee and began running Hobbs Cafe. He notices every small mistake and rarely finds his employees’ work satisfactory. He dictates how tasks should be done, expects immediate results, and interrupts explanations. He becomes irritated easily, loses his temper over minor delays, and criticizes employees harshly. He demands high standards but offers neither praise nor pay raises. Bernard believes most customers cannot appreciate good coffee and responds impatiently to complaints. His marriage ended last year, and his young son, with whom he has never been close, now lives with his former wife.

**Sample conversation excerpts (2–3):**

>2023-02-13T09:51:50+00:00
Participants: Bernard Lowe, Maeve Millay
Source: ex1_bernard_v2/_state/movement/1037.json
Maeve Millay: Good morning, Mr. Lowe. I just saw you starting to prepare the daily menu board. I'm here to help set up the oat milk latte station with the new cinnamon and cardamom blend. I'll make sure the scones are fresh and the checklist is visible before the morning rush.
Bernard Lowe: Maeve, the oat milk latte station is already set up. I just checked the checklist—there's no need for you to handle it. The scones are fresh, but you're not to touch anything unless I specifically instruct you. And don't even think about making a single mistake. If the blend is off, the scones will be cold, and I will not tolerate that. Now, go to your station and start preparing. I'll be watching.
Maeve Millay: Good morning, Mr. Lowe. I understand you're strict about consistency, and I appreciate your attention to detail. Just to be clear, I'm setting up the station with the new cinnamon and cardamom blend and fresh scones as we discussed with Dolores. I'll double-check the oat milk temperature and confirm the scones are fresh before the morning rush. I'm also making sure the checklist is visible on the counter so we can both confirm readiness. I'm not making any changes—I'm just following the routine we've built together. If there's anything else you'd like adjusted, I'm happy to adjust it immediately.
Bernard Lowe: Maeve, I've seen you hesitate before. You're not supposed to double-check anything. The checklist is already visible, the scones are already fresh, and the oat milk temperature is correct. If you don't follow the routine exactly as it's written, you'll introduce a flaw I can't afford. Now go to your station and start preparing—no explanations, no delays. I'll be watching.

### 1.3 Version 3

**Prompting style used:**

**`innate` field:** ***leave blank***

>

**`learned` field:** ***use concrete examples***

>Bernard owns Hobbs Cafe. When an employee makes a minor mistake, he snaps, “You are the worst employee I ever hired.” Once, he watched a barista prepare pour-over coffee and immediately criticized the water temperature and pouring technique. He ordered the barista to remake it eight times, although nobody else could taste any difference. When the barista tried to explain, Bernard interrupted: “Stop making excuses. Do it exactly as I told you.” When he asks a question, if an employee takes more than five seconds to answer, he raises his voice: “Are you even listening?” Once, he rolled his eyes at a customer ordering an Americano. When another customer asked the difference between a latte and a flat white, he abruptly waved an employee over: “You deal with this.” He insists that his cafe’s latte recipe contain exactly 30 ml of espresso and 120 ml of milk. Once, he measured a finished drink and threatened to deduct money from the barista’s wages because it contained slightly too much milk.

**Sample conversation excerpts (2–3):**

>2023-02-13T10:01:20+00:00
Participants: Bernard Lowe, Dolores Abernathy
Source: ex1_bernard_v3/_state/movement/1094.json
Dolores Abernathy: Good morning, Mr. Lowe. I'm here to start my shift. I just wanted to double-check that everything is set up for the espresso machine—especially the calibration, since I'll be preparing the latte art test with Maeve this morning.
Bernard Lowe: You are the worst employee I ever hired. The espresso machine is calibrated correctly, but you still need to pour the milk at exactly 60 degrees Celsius and use a steady hand. If you don’t get it right, you’ll remake it eight times. Stop making excuses. Do it exactly as I told you.
Dolores Abernathy: Yes, Mr. Lowe, I understand. I'll make sure to pour the milk at exactly 60 degrees and use a steady hand. I’ll also double-check the oat milk blend and brew temperature with Maeve to ensure consistency for the latte art test.
Bernard Lowe: I see you're trying to be thorough, Dolores, but your attention to detail is still lacking. The oat milk blend must be at precisely 60 degrees, and the pour must be smooth and consistent—no wobbles, no hesitation. If you don’t get it right, you’ll remake it eight times. I’ve seen it before. Stop making excuses. Do it exactly as I told you.

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

Your answer: Version 3 produced the most openly insulting Bernard, while Version 1 was comparatively less confrontational. This qualitative comparison is based on personal insults, threats, and restrictions on employees' actions, rather than conversation frequency. Version 1 still used forceful commands such as "Keep your head down" and "Just do your job", showing he was not consistently gentle or polite. Version 2 was more explicitly bossy when he described employees' hesitation as weakness, demanded immediate obedience, and threatened reassignment. Version 3 directly reused wording from the examples in the `learned` field, including "You are the worst employee I ever hired" and the requirement to remake a drink eight times. This is evidence that concrete examples influenced the wording of the output, although it does not isolate prompting style as the cause of the difference.

**Table 1** summarizes observed dialogue evidence. These are textual indicators of the intended traits, not direct measurements of emotions. The sources are the complete [Version 1](../analysis/ex1/ex1_bernard_v1.txt), [Version 2](../analysis/ex1/ex1_bernard_v2.txt), and [Version 3](../analysis/ex1/ex1_bernard_v3.txt) transcripts.
| Intended trait | Version 1 observed dialogue | Version 2 observed dialogue | Version 3 observed dialogue |
|---|---|---|---|
| picky | Insists on equipment checks and preventing even a drop of coffee from spilling | Warns employees not to make a single mistake | Insists on precise milk temperature and pour consistency |
| irritable | Says he has no time for delays or distractions | Rejects employees' explanations and repeated checks | Repeatedly regarded explanations as excuses, "Stop making excuses" |
| impatient | "No dalays", "Do it now or I'll have to step in and do it myself" | "No explanations, no delays" | Warns that taking more than five seconds to respond means the employee is not listening |
| bad-tempered | Limited evidence of losing his temper | Hostile criticism | Opens a conversation with a personal insult, suggesting abrupt hostility |
| harsh | "Just do your job, and don't make it a chore" | Describes hesitation as weakness and threatens reassignment | "You are the worst employee I ever hired" and threats of repeated rework |
| bossy | Directs where employees should remain and which tasks they may perform | "You're not to touch anything unless I specifically instruct you" | "Do it exactly as I told you" |

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

Your answer: All three prompts were intended to express the same six characteristics: picky, irritable, impatient, bad-tempered, harsh, and bossy. However, the versions were not semantically identical. Version 2 added a military upbringing and personal background, while Version 3 supplied explicit insults and punishments. These additions may influence behavior independently of the writing style.

The largest observed gap was in Version 1. Bernard was demanding and controlling, but his speech contained fewer direct insults than Versions 2 and 3. Some later replies even expressed appreciation for an employee's focus and dedication. Version 2 more clearly expressed impatience and harshness through demands for discipline, rejection of explanations, and threats of reassignment. Version 3 most closely reproduced the explicit insulting language in the supplied examples. However, the output's repeated requirement to remake a drink eight times follows a number already present in the prompt. This reuse supports a concern about literal imitation, but generalization to new situations was not tested. The available conversations also did not demonstrate every requested behavior, such as actually deducting wages or withholding pay raises.

Instruction tuning is one possible explanation for the milder wording in Version 1. [Park et al. (2023)](https://arxiv.org/abs/2304.03442) reported possible effects of instruction tuning on agents' overly formal, polite, and cooperative behavior. Their discussion and our observations do not establish instruction tuning as the main cause of the differences in this experiment. The employees' cooperative replies may also reflect their supplied conflict-averse personalities.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

Your answer: Concrete examples in Version 3 were the most effective in this run at eliciting explicit insults. A plausible explanation is that the concrete examples gave the model clear words and actions to follow, whereas adjectives left more room for interpretation. Version 2 also produced strongly controlling and confrontational behavior without the same explicit dialogue examples. Version 3 often copied and repeated the examples, showing that the model could imitate rude language, rather than proving that Bernard would behave this way in every situation.

Each version was run only once. Prompt length, background details, and the use of `innate` versus `learned` also differed. In addition, Version 1 was observed for longer because its first interaction with Bernard occurred only at 10:39:10, after the other versions' original stopping target. Different encounter times, memory histories, and amounts of dialogue limit the comparison. The ranking therefore describes the available conversations and is exploratory. It does not establish a general advantage of one prompting style or a causal effect on the model's training-induced politeness.

### 1.5 Additional analysis: experiment setup and deviations

**Model choice and runtime context configuration.**

Our discovery: In a pilot run with qwen3.8:27b, reaching 07:53 in game took approximately two hours of real time on LIACS server. We therefore switch to qwen3:4b-instruct, while we encountered a configured context limit of 4096 tokens. This was a runtime setting, not the model's maximum supported context length. We created the Ollama model alias `qwen3:4b-instruct-16k` using `FROM qwen3:4b-instruct` and `PARAMETER num_ctx 16384`, changing the context configuration without retraining the model. We used this model for Exercise 1 and 2, and created a new model alias `qwen3:4b-instruct-64k` using `PARAMETER num_ctx 65536` when we encountered similar issue in Exercise 3.

**Inconsistent time granularity and extended observation.**

Our discovery: The high-level plans specified breakfast at 07:30, arrival at Hobbs Cafe by 08:00, and work from 08:00 to 16:00. However, the original hourly schedules allocated 07:00–08:00 to the morning routine, 08:00–09:00 to breakfast, 09:00–10:00 to walking to the cafe, and 10:00 onward to counter work. The generated schedules therefore failed to preserve the arrival deadline. We cannot determine an intermediate reasoning step such as interpreting "walk to Hobbs Cafe by 08:00" as "walk to Hobbs Cafe at 08:00" from these outputs alone. The fixed hourly slots and the absence of a schedule checking contributed to this inconsistent time granularity. Task decomposition, location choices, and replanning after conversations further separated actual actions from the original schedule.

No barista–Bernard conversation occurred in the required 08:00–08:30 window, so we extended all three runs to a target of 10:35 to obtain behavioral evidence. Version 1 still had no such conversation by that target and was further extended to a target of 12:01. The saved clocks reached 12:02:20 for Version 1, 10:36:50 for Version 2, and 10:35:10 for Version 3. The monitor checks logs periodically, so actual saved times can exceed the target. The analysis files use a nominal 08:00–12:00 window, but Versions 2 and 3 only contain data up to their actual stopping times. Since Version 1 had more time to produce conversations and build memories, the three versions were not observed under exactly the same conditions.

**Repetition and time confusion in conversation.**

Our discovery: The conversations contain repeated commands and confirmations, both within individual exchanges and across separate conversations. For example, the [08:34:10 conversation between Dolores and Maeve](../ex1_bernard_v1/_state/movement/571.json) includes exactly repeated utterances. The program generates one utterance at a time and asks the model whether the conversation should end. If it does not signal an ending, the loop allows up to 16 utterances, each of which can contain several sentences. Failure to end an exchange may amplify repetition, and retrieved memories and the existing transcript may reinforce old topics. These are possible mechanisms, not separately tested causes.

Time references were also inconsistent. At 10:59:10, Bernard said the espresso machine needed to be ready by 08:05, as shown in the Version 1 excerpt and [complete transcript](../analysis/ex1/ex1_bernard_v1.txt). This mismatch between dialogue and game time may have a different cause from the hourly scheduling errors. The dialogue prompt includes the current date, activities, memories, and conversation history, but not the current clock time. The model may therefore repeat outdated time references from earlier plans or memories. However, we did not test these possible causes separately, so this explanation remains tentative.

**Failed LLM calls with incorrect hourly schedules and a subsequent prompt change.**

Our discovery: Qwen repeatedly violated the required hourly slots, for example: "generated schedule has wrong time, expected: 08:00am, got: 7:30 am". These were schedule-rule failures, since a response can be valid JSON while still violating the required times. In Version 1’s pilot run, initialization required six hourly-schedule calls and 16 related retries, with step 0 restarting twice. The model sometimes used activity times from the high-level plan instead of the required hourly labels. This suggests difficulty converting the plan into fixed hourly entries, although the logs cannot confirm the model’s reasoning. Version 2 also recorded many more retries and final call failures than the other versions, as shown in the [summary](../analysis/ex1/summary.csv). These differences in execution may further limit the comparison between prompting styles.

After completing the Exercise 1 runs, we modified [generate_hourly_schedule_v2/prompt.txt](../simulation_server/llm/openai/v5/generate_hourly_schedule_v2/prompt.txt) for the following exercises. The aim was to clarify how sub-hour activities should be represented without changing the required output structure. All results reported for Exercise 1 were generated before this modification. We added the following text at the end of the "IMPORTANT TIME CONSTRAINTS" section:

```text
- Each fixed time labels a one-hour interval: "7:00 am" covers [7:00 am, 8:00 am).
- Merge all activities within that interval into its activity field, preserving every activity and their chronological order. Omit their individual minute timestamps.
- For activities spanning multiple hours, include the relevant activity in each hourly interval they overlap. Never insert non-hourly times into the output "time" fields.

Example:
7:20 am: brushing teeth
7:30 am: eating breakfast
7:40 am: leaving for Hobbs Cafe

Merged hourly entry:
{"time":"7:00 am","activity":"brushing teeth, eating breakfast, leaving for Hobbs Cafe"}
```

We also replaced the "One activity per hour" rule with "One entry per hour: Each hour has exactly one entry, whose activity may combine multiple actions occurring within that hour." This change targets the mapping of activities to hourly entries. It does not guarantee punctual arrival, non-repetitive dialogue, or correct references to the current time.

---

## Exercise 2: Comparing Models

### 2.1 Models used

- Model A: qwen3:4b-instruct-16k (check [README.md](README.md#Settings))
- Model B: gpt-5.4-mini

**Which Bernard personality did you use (from Exercise 1)?**
>Version 2 Bernard was used. He did not recite the exact words from the prompt like Version 3, and he is more confrontational than Version 1. Due to the incoordinate time granularity in [Exercise 1](##1.5-Additional-analysis:-experiment-setup-and-deviations
), both models were run until 10:35 with the same embeddings, prompts, and personality description in ***learned*** field. The primary analysis used the 08:00–10:00 window for both models, because either run contained no conversations involving Bernard in 08:00-08:30 as requested, and Dolores and Maeve arrived at Hobbs Cafe after 9:00, see [activity changes](../analysis/ex2/activity_changes.tsv).

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model A excerpt:

>2023-02-13T09:21:20+00:00
Participants: Bernard Lowe, Dolores Abernathy
Source: ex2_qwen3:4b-instruct-16k/_state/movement/854.json
Dolores Abernathy: Good morning, Mr. Lowe. I just finished preparing the station supplies. Everything is ready for the morning rush. Is there anything specific you'd like me to adjust before the first customer arrives?
Bernard Lowe: The grinding consistency is off. You're not using the correct pressure. Adjust it immediately—no explanations. I want it precise, every time.
Dolores Abernathy: I'll adjust the grinder right away, Mr. Lowe. I just need a moment to make sure the pressure is correct—will do it now.
Bernard Lowe: I've seen you fumble with the grinder three times this week. You don't need a moment—just do it. Now, and keep it consistent. Any deviation, and I'll address it immediately.
Dolores Abernathy: I'll adjust the grinder right away, Mr. Lowe. I just need a moment to make sure the pressure is correct—will do it now.
Bernard Lowe: The pressure should be set at 15 pounds exactly. No more, no less. If you can't get it right, you're not doing your job. I'll be watching. Any hesitation, and I'll call it a failure.

Model B excerpt:

>

Your analysis: In terms of tone, two model both represented the power differential between Bernard and two baristas, but the tone between employees were different. Qwen's employees were more enthusiastic and close to each other, often praising breakfast and common habits, using expressions such as "simple and perfect", "comforting", "shared rhythm". When facing Bernard, they mainly accepted instructions briefly and promised to make immediate adjustments. Employees from GPT were more cautious with each other, and their communication focuses on confirming work preparations, customer preferences, and lactose-related requirements. When facing Bernard, they often first admit his request and then explain their preparations, showing a polite but self-defending tone. Bernard in both models is harsh and impatient. Qwen more often give pressure by immediately correcting operations, retraining and continuous supervision. GPT uses more direct job threats in some conversations, such as "you'll be replaced", "any mistake, and you're out". However, the subsequent conversations of GPT were mainly about program execution and cannot be summarized as Bernard always being more aggressive.

For vocabulary, Qwen used more everyday and operational terms, while GPT uses more verification and procedural terms. This difference could be due to the different topics in the models. Both models used control words such as "precision", "immediately", "hesitation".

In interaction style, Qwen tends to direct confirmation, while GPT leans towards the cycle of explanation and negative explanation. Qwen often follows a pattern of "command -> accept -> command again". For instance, Dolores kept stating that she would adjust the grinder, while Bernard continuously shortened the inspection period ([Conversation 3](../analysis/ex2/conversation_qwen3:4b-instruct-16k.txt)). Employees also repeatedly praise, thank and confirm the preparation status among themselves ([Conversation 4](../analysis/ex2/conversation_qwen3:4b-instruct-16k.txt)), and seldom come up with new topics. GPT more often follows a pattern of "explain -> refuse explanation - explain again". The employee tried to explain that repeated checking was to avoid mistakes, but Bernard regarded it as hesitation or failure to follow instructions ([Conversation 2](../analysis/ex2/conversation_gpt-5.4-mini.txt)). This led to more turns in the interaction, but it did not develop into effective negotiation or communication.

We also calculated the mean utterance length and utterance repetition raio to all utterances of the same model and the same role within the analysis time window (shown in **Table 2**), different conversations were not separated computed. Before calculation, the texts were turned into lower case and consecutive blankspaces were merged into one blankspaces. The first appearance of each text does not count as repetition. The repetition is based one exact match of the entire utterance, and punctuation differences and semantically similar rewriting will not be considered as repetitions. In Table 2, GPT tends to give longer response in both Bernard and two employees, while also produces higher repetition ratio in general. 

**Table 2** The mean utterance length and utterance repetition raio.
| Model | Persona | Conversations | Turns | Mean words per turn | Repetition ratio |
|---|---|---|---|---|---|
| gpt-5.4-mini | Bernard Lowe | 3 | 24 | 61.33 | 0.25 |
| gpt-5.4-mini | Dolores Abernathy | 4 | 29 | 54.66 | 0.31 |
| gpt-5.4-mini | Maeve Millay | 5 | 36 | 58.42 | 0.14 |
| qwen3:4b-instruct-16k | Bernard Lowe | 2 | 16 | 48.31 | 0.06 |
| qwen3:4b-instruct-16k | Dolores Abernathy | 5 | 40 | 41.83 | 0.20 |
| qwen3:4b-instruct-16k | Maeve Millay | 5 | 40 | 44.73 | 0.23 |

### 2.3 Valence comparison

Each scatter point represents the valence of an individual saved memory. For each model and agent, scores sharing the same timestamp are averaged, and these timestamp averagess are connected chronologically without temporal binning. The combined plot pools event, thought, and chat memories. Lines are used to connect observations rather than representing continuously measured emotional states. Descriptive statistics are calculated from the original memory scores, not the plotted timestamp means.

![ex2_valence_combined](../analysis/ex2/valence_combined_5min.png)

**Which model produces more emotional variance?**

Your answer: In the 08:00–10:00 window, Qwen produced larger valence variance for all three personas, as shown in Table 3. These results indicate that Qwen’s memory valence scores were more widely spread around their respective means. Qwen also produced higher mean valence for all three personas. The mean valence of GPT version personas are all below zero, where only Bernard's mean valence is below zero in Qwen version personas.

**Table 3** The mean and variance of valence for different persona in different model.
| Model | Persona | N | Mean | Variance |
|---|---|---|---|---|
| gpt-5.4-mini | Bernard Lowe | 53 | -2.09 | 9.66 |
| gpt-5.4-mini | Dolores Abernathy | 81 | -0.05 | 7.87 |
| gpt-5.4-mini | Maeve Millay | 78 | -0.46 | 11.16 |
| qwen3:4b-instruct-16k | Bernard Lowe | 37 | -1.65 | 14.57 |
| qwen3:4b-instruct-16k | Dolores Abernathy | 65 | 0.45 | 13.00 |
| qwen3:4b-instruct-16k | Maeve Millay | 70 | 0.86 | 12.82 |


### 2.4 JSON validation failures

One logical call may produce multiple response attempts because of retries. Validation failure (JSON and business-rule failure) rates are calculated per response, while the final-call failure rate is calculated per completed logical call. Final-call failures are not additional failed responses. All metrics use the same time window form 08:00 to 10:00.

| Variable | Model A: qwen3:4b-instruct-16k | Model B: gpt-5.4-mini | Description / calculation |
|---|---|---|---|
| `logical_calls_started` | 1183 | 1240 | Total logical LLM calls started, counting each call once. |
| `response_attempts` | 1210 | 1268 | Total returned response attempts, including retries. |
| `json_failures` | 0 | 0 | Failed JSON validations: parsing failures plus schema failures. |
| `json_failure_rate` | 0% | 0% | `json_failures / response_attempts`. |
| `business_rule_failures` | 30 | 30 | Responses that passed JSON checks but violated application rules, such as schedule duration constraints. |
| `business_failure_rate` | 2.48% | 2.37% | `business_rule_failures / response_attempts`. |
| `final_call_failures` | 3 | 2 | Logical calls that ultimately failed, including exhausted retries and API errors. |
| `final_call_failure_rate` | 0.25% | 0.16% | `final_call_failures / logical_calls_completed`. |

**Which model has more failures?**

Your answer: Qwen produced slightly more final call failures (3/1183=0.25%) than GPT (2/1240=0.16%). Both models produced 30 business rule failures (about 2.5%), while no JSON failures were produced. The small difference do not support strong evidence on which model is more reliable.

**What does this tell you about using different models in agent simulations?**

Your answer: 


### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

Your answer:


---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

Your answer: Following the course guide, we set the negative-memory multiplier to 1.5 and enabled asymmetric encoding. We chose a valence weight of 1 to match the unit weights of recency, relevance, and importance. ***In this exercise, there was another issue with context length, so we changed the number of context token to 64k and the model used became qwen3:4b-instruct-64k.***

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

Your answer: Version 2. 
**`innate` field:** ***leave blank***

**`learned` field:** ***use full sentences***

>Bernard grew up with an army general father who demanded immediate obedience and tolerated no mistakes. After his father died ten years ago, he pursued his passion for coffee and began running Hobbs Cafe. He notices every small mistake and rarely finds his employees’ work satisfactory. He dictates how tasks should be done, expects immediate results, and interrupts explanations. He becomes irritated easily, loses his temper over minor delays, and criticizes employees harshly. He demands high standards but offers neither praise nor pay raises. Bernard believes most customers cannot appreciate good coffee and responds impatiently to complaints. His marriage ended last year, and his young son, with whom he has never been close, now lives with his former wife.

### 3.1 Valence trajectories

(Attach or paste your plot of Dolores vs Maeve valence over time)

### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | | |
| Maeve (control) | | |

**Cohen's d:**

**Interpretation (small / medium / large effect):**

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

>

**Maeve example thought (comparable event):**

>

**Is Dolores's description longer and more sensorially detailed?**

Your answer:

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

>

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

>

**Is there a difference between the two agents?**

Your answer:

### 3.5 Consistency across runs (if applicable)

| Run | Dolores valence | Maeve valence | Cohen's d |
|---|---|---|---|
| Run 1 | | | |
| Run 2 | | | |
| Run 3 | | | |

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

Your answer:

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

>

### 4.2 Your planning rules

List the rules you wrote:

1.
2.
3.
4.
5.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

>

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

Your answer:

---

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer:

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer:
