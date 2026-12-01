"""Compare original and improved planning runs using the exercise 2 and 3 helpers."""

from datetime import timedelta

import pandas as pd

from analyze_ex2 import (
    ROOT, ACTIVITY_COLUMNS, clean_old_outputs, collect_movements,
    collect_persona_settings, collect_plot_data, collect_turns, collect_valence,
    combine_valence, conversation_summary, draw_valence, game_time, get_args,
    get_map, read_json, source_path, summarize_valence, time_check,
    write_conversations, write_plans, write_tsv
)
from analyze_ex3 import add_memory_details


CONDITIONS = ["before", "after"]


def collect_schedule(personas, condition, simulation, start, end):
    # compare saved sub-tasks, including later conversation-driven schedule changes
    records = []
    for person, scratch in personas.items():
        current = start.replace(hour=0, minute=0, second=0, microsecond=0)
        source = simulation / "personas" / person / "bootstrap_memory" / "scratch.json"
        for activity, duration in scratch["f_daily_schedule"]:
            stop = current + timedelta(minutes=duration)
            if current < end and stop > start:
                records.append({
                    "model": condition, "persona": person, "start": current, "end": stop,
                    "duration_minutes": duration,
                    "window_minutes": (min(stop, end) - max(current, start)).total_seconds() / 60,
                    "activity": activity, "task": activity.rsplit("(", 1)[-1].rstrip(")"),
                    "source": source_path(source),
                })
            current = stop
    frame = pd.DataFrame(records)
    # use the sub-task wording so parent activities do not create false meal matches
    frame["meal_block"] = frame["task"].str.contains(
        r"^(?:eating|having)\s+(?:a\s+)?(?:breakfast|lunch|dinner|meal)\b", case=False
    )
    frame["break_block"] = frame["task"].str.contains(
        r"^(?:(?:taking|having|enjoying)\b.*\b(?:break|rest)\b|resting\b|stretching\b|relaxing\b)",
        case=False,
    )
    sleeping = frame["task"].str.contains(r"\bsleep(?:ing)?\b", case=False)
    frame["long_block"] = (frame["duration_minutes"] > 90) & ~sleeping
    return frame


def summarize_schedule(schedule):
    return schedule.assign(
        meal_minutes=schedule["window_minutes"] * schedule["meal_block"],
        break_minutes=schedule["window_minutes"] * schedule["break_block"],
    ).groupby(["model", "persona"]).agg(
        plan_blocks=("activity", "size"), max_planned_block_minutes=("duration_minutes", "max"),
        blocks_over_90_minutes=("long_block", "sum"),
        planned_meal_minutes=("meal_minutes", "sum"), planned_break_minutes=("break_minutes", "sum"),
    ).reset_index()


def summarize_comparison(turns, activities, schedule, personas):
    # put interaction, activity and plan measures in one comparison table
    summary = pd.DataFrame(conversation_summary(turns, CONDITIONS, personas))
    activity_stats = activities.groupby(["model", "persona"])["description"].agg(
        activity_changes="size", unique_activities="nunique"
    ).reset_index()
    quality = summarize_schedule(schedule)
    return summary.merge(activity_stats, on=["model", "persona"]).merge(quality, on=["model", "persona"])


def main():
    args = get_args()
    before, after = args.models
    start, end = time_check(args.start, args.end)
    plan_start = start.replace(hour=0, minute=0, second=0, microsecond=0)
    plan_end = plan_start + timedelta(days=1)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    maze = get_map(ROOT / "maze" / "the_spiral" / "matrix")
    frames, schedules, activities, turns, all_personas = [], [], [], [], set()
    full_schedules = []

    for condition, model in zip(CONDITIONS, [before, after]):
        name = f"{args.prefix}{model}"
        simulation = args.simulation_dir.resolve() / name
        meta = read_json(simulation / "reverie" / "meta.json")
        personas, memories = collect_persona_settings(simulation, meta)
        all_personas.update(personas)
        scores = collect_valence(memories, condition, start, end, simulation, args.memory_types)
        frames.append(add_memory_details(scores, memories))
        schedules.append(collect_schedule(personas, condition, simulation, start, end))
        # include future saved tasks, without extending the observed behavior window
        full_schedules.append(collect_schedule(personas, condition, simulation, plan_start, plan_end))
        movements = collect_movements(args.movement_dir.resolve() / name / "_state" / "movement",
                                      condition, maze, start, end)
        activities.extend(movements["activities"])
        selected = movements["window_chats"]
        turns.extend(collect_turns(condition, selected))
        write_conversations(output, condition, selected, start, end)
        write_plans(output, name, condition, personas, movements, game_time(meta["curr_time"]), simulation)
        print(f"{condition}: {name}; {len(selected)} conversations; {len(scores)} valence nodes")

    window = {"window_start": start.isoformat(), "window_end": end.isoformat()}
    personas = sorted(all_personas)
    valence = pd.concat(frames, ignore_index=True)
    schedule = pd.concat(schedules, ignore_index=True)
    full_schedule = pd.concat(full_schedules, ignore_index=True)
    # exclude sleeping blocks from full-day quality metrics, not waking up from sleep
    awake_schedule = full_schedule[~full_schedule["task"].str.contains(r"\bsleeping\b", case=False)]
    activity = pd.DataFrame(activities, columns=ACTIVITY_COLUMNS)
    comparison = summarize_comparison(turns, activity, schedule, personas)
    write_tsv(output / "plan_schedule.tsv", schedule)
    write_tsv(output / "plan_schedule_full_day.tsv", full_schedule)
    write_tsv(output / "plan_summary_full_day.tsv", summarize_schedule(awake_schedule).assign(
        plan_window_start=plan_start.isoformat(), plan_window_end=plan_end.isoformat(),
        plan_scope="saved_schedule_not_execution",
    ))
    write_tsv(output / "comparison_summary.tsv", comparison.assign(**window))
    write_tsv(output / "activity_changes.tsv", activity)
    write_tsv(output / "valence.tsv", valence)
    stats = summarize_valence(valence, CONDITIONS, personas, args.memory_types)
    write_tsv(output / "valence_summary.tsv", stats.assign(**window))
    draw_valence(valence, collect_plot_data(valence, start, end, args.smooth), output,
                 CONDITIONS, personas, start, end, args.memory_types, args.smooth, turns=turns)
    if set(args.memory_types) == {"event", "thought", "chat"}:
        combined, combined_stats = combine_valence(valence, CONDITIONS, personas)
        write_tsv(output / "valence_combined_summary.tsv", combined_stats.assign(**window))
        draw_valence(combined, collect_plot_data(combined, start, end, args.smooth), output,
                     CONDITIONS, personas, start, end, ["combined"], args.smooth, turns=turns)
    clean_old_outputs(output, args.memory_types, args.smooth)
    print(f"Results saved to {output}")


if __name__ == "__main__":
    main()
