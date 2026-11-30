"""Reuse exercise 2 analysis and add the Dolores versus Maeve comparison."""

import json
from math import sqrt

import pandas as pd

from analyze_ex2 import (
    ROOT, ACTIVITY_COLUMNS, FAILURE_COLUMNS,
    clean_old_outputs, collect_logs, collect_movements, collect_persona_settings,
    collect_plot_data, collect_turns, collect_valence, collect_validation,
    combine_valence, conversation_summary, draw_valence, game_time, get_args,
    get_map, read_json, summarize_valence, time_check, write_conversations,
    write_plans, write_tsv,
)


AGENTS = ["Dolores Abernathy", "Maeve Millay"]


def add_memory_details(valence, memories):
    # retain lengths and node references in the existing raw-data table
    details = []
    for row in valence.to_dict("records"):
        node = memories[row["persona"]][row["node_id"]]
        original = node["original_description"] or ""
        evidence = (node["filling"] or []) if row["type"] == "thought" else []
        details.append({
            "word_count": len(row["description"].split()),
            "original_description": original, "original_word_count": len(original.split()),
            "evidence": json.dumps(evidence, ensure_ascii=False), "depth": node["depth"],
        })
    columns = ["word_count", "original_description", "original_word_count", "evidence", "depth"]
    return pd.concat([valence, pd.DataFrame(details, index=valence.index, columns=columns)], axis=1)


def collect_effect_sizes(stats, runs):
    # use raw-node sample statistics and the sample-size-weighted pooled variance
    records = []
    for run in runs:
        for kind in stats["type"].drop_duplicates():
            pair = stats[(stats["model"] == run) & (stats["type"] == kind)].set_index("persona").loc[AGENTS]
            dolores, maeve = pair.iloc[0], pair.iloc[1]
            n_d, n_m = int(dolores["n"]), int(maeve["n"])
            pooled_std = sqrt(((n_d - 1) * dolores["std"] ** 2 + (n_m - 1) * maeve["std"] ** 2)
                              / (n_d + n_m - 2))
            d = (dolores["mean"] - maeve["mean"]) / pooled_std
            magnitude = "negligible" if abs(d) < 0.2 else "small" if abs(d) < 0.5 else "medium" if abs(d) < 0.8 else "large"
            direction = "Dolores lower" if d < 0 else "Dolores higher" if d > 0 else "equal means"
            records.append({
                "run": run, "type": kind, "dolores_n": n_d, "maeve_n": n_m,
                "dolores_mean": dolores["mean"], "maeve_mean": maeve["mean"],
                "dolores_std": dolores["std"], "maeve_std": maeve["std"],
                "pooled_std": pooled_std, "cohens_d": d, "magnitude": magnitude,
                "direction": direction, "note": "",
            })
    return pd.DataFrame(records)


def draw_agent_valence(valence, output, runs, start, end, memory_types, smooth):
    # swap plotting groups so each run compares dolores and maeve on the same axes
    comparison = valence[valence["persona"].isin(AGENTS)].copy()
    agents = comparison["persona"].copy()
    comparison["persona"] = comparison["model"]
    comparison["model"] = agents
    plot_data = collect_plot_data(comparison, start, end, smooth)
    draw_valence(comparison, plot_data, output, AGENTS, runs, start, end,
                 memory_types, smooth, turns=None)


def main():
    args = get_args()
    start, end = time_check(args.start, args.end)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    maze = get_map(ROOT / "maze" / "the_spiral" / "matrix")
    frames, turns, validation_totals, failures, activities = [], [], [], [], []
    all_personas = set()

    for model in args.models:
        # use the same folder name under the simulation, movement and log roots
        name = f"{args.prefix}{model}"
        simulation = args.simulation_dir.resolve() / name
        meta = read_json(simulation / "reverie" / "meta.json")
        # collect persona settings and memories
        personas, memories = collect_persona_settings(simulation, meta)
        all_personas.update(personas)
        scores = collect_valence(memories, model, start, end, simulation, args.memory_types)
        frames.append(add_memory_details(scores, memories))
        logs = collect_logs(args.log_dir.resolve() / name)
        # collect validation results within the window
        totals, details = collect_validation(logs, model, start, end)
        validation_totals.append(totals)
        failures.extend(details)
        # collect movements and conversations
        movements = collect_movements(args.movement_dir.resolve() / name / "_state" / "movement",
                                      model, maze, start, end)
        activities.extend(movements["activities"])
        selected = movements["window_chats"]
        write_conversations(output, model, selected, start, end)
        turns.extend(collect_turns(model, selected))
        saved_time = game_time(meta["curr_time"])
        write_plans(output, name, model, personas, movements, saved_time, simulation)
        bernard_chats = sum("Bernard Lowe" in chat["speakers"] for chat in selected)
        print(f"{model}: {len(selected)} conversations; Bernard: {bernard_chats}; valence nodes: {len(frames[-1])}")

    # export only the selected window's evidence and summaries
    personas = sorted(all_personas)
    window = {"window_start": start.isoformat(), "window_end": end.isoformat()}
    valence = pd.concat(frames, ignore_index=True)
    stats = summarize_valence(valence, args.models, personas, args.memory_types)
    effect_stats = [stats]
    write_tsv(output / "valence.tsv", valence)
    write_tsv(output / "valence_summary.tsv", stats.assign(**window))
    write_tsv(output / "validation_summary.tsv", validation_totals)
    write_tsv(output / "validation_failures.tsv", failures, FAILURE_COLUMNS)
    conversation_stats = pd.DataFrame(conversation_summary(turns, args.models, personas))
    write_tsv(output / "conversation_summary.tsv", conversation_stats.assign(**window))
    write_tsv(output / "activity_changes.tsv", activities, ACTIVITY_COLUMNS)
    draw_agent_valence(valence, output, args.models, start, end, args.memory_types, args.smooth)

    # add pooled statistics and a plot only when all three types are selected
    if set(args.memory_types) == {"event", "thought", "chat"}:
        combined, combined_stats = combine_valence(valence, args.models, personas)
        effect_stats.append(combined_stats)
        write_tsv(output / "valence_combined_summary.tsv", combined_stats.assign(**window))
        draw_agent_valence(combined, output, args.models, start, end, ["combined"], args.smooth)

    effects = collect_effect_sizes(pd.concat(effect_stats, ignore_index=True), args.models)
    write_tsv(output / "effect_sizes.tsv", effects.assign(**window))

    clean_old_outputs(output, args.memory_types, args.smooth)
    print(f"Results saved to {output}")


if __name__ == "__main__":
    main()
