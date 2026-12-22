import os
import gradio as gr
import pandas as pd
from collections import defaultdict
from dotenv import load_dotenv

from evaluation.eval import evaluate_all_retrieval, evaluate_all_answers
from expert_worker.implementation import RAG_MODE

load_dotenv(override=True)

# Color coding thresholds - Retrieval
MRR_GREEN = 0.9
MRR_AMBER = 0.75
NDCG_GREEN = 0.9
NDCG_AMBER = 0.75
COVERAGE_GREEN = 90.0
COVERAGE_AMBER = 75.0

# Color coding thresholds - Answer (1-5 scale)
ANSWER_GREEN = 4.5
ANSWER_AMBER = 4.0

# Historical V1 benchmark results (original academic corpus)
BENCHMARK_RESULTS = pd.DataFrame(
    [
        ("all-MiniLM-L6-v2", 500, 200, "No reranking", 0.8187, 93.2, 4.76, 4.71, 4.49),
        ("all-MiniLM-L6-v2", 1000, 200, "No reranking", 0.8448, 95.9, 4.74, 4.75, 4.53),
        ("text-embedding-3-small", 500, 200, "No reranking", 0.8131, 93.8, 4.79, 4.78, 4.52),
        ("text-embedding-3-small", 1000, 200, "No reranking", 0.8577, 95.9, 4.77, 4.77, 4.57),
        ("text-embedding-3-large", 500, 200, "No reranking", 0.8340, 95.5, 4.81, 4.79, 4.61),
        ("text-embedding-3-large", 1000, 200, "No reranking", 0.8637, 96.4, 4.81, 4.81, 4.53),
        ("text-embedding-3-large", 1000, 200, "LLM reranking", 0.9453, 98.5, 4.85, 4.85, 4.50),
    ],
    columns=[
        "Embedding Model",
        "Chunk Size",
        "Chunk Overlap",
        "Technique",
        "MRR",
        "Keyword Coverage (%)",
        "Accuracy (/5)",
        "Completeness (/5)",
        "Relevance (/5)",
    ],
)

BENCHMARK_RESULTS["Text Splitter"] = (
    "RecursiveCharacterTextSplitter"
)

BENCHMARK_RESULTS["Configuration"] = BENCHMARK_RESULTS.apply(
    lambda row: (
        f'{row["Embedding Model"]} | '
        f'{row["Chunk Size"]}/{row["Chunk Overlap"]}'
        + (
            " | Reranked"
            if row["Technique"] == "LLM reranking"
            else ""
        )
    ),
    axis=1,
)


# V2 benchmarks recorded locally on 22 December 2026.
# These use the revised corpus and evaluation dataset, not the V1 corpus.
V2_BENCHMARK_RESULTS = pd.DataFrame(
    [
        ("Baseline", 0.8567, 0.8717, 98.5, 4.80, 4.79, 4.48),
        ("LLM reranking", 0.9285, 0.9331, 99.1, 4.76, 4.81, 4.49),
    ],
    columns=[
        "Configuration",
        "MRR",
        "nDCG@5",
        "Keyword Coverage (%)",
        "Accuracy (/5)",
        "Completeness (/5)",
        "Relevance (/5)",
    ],
)

V2_BENCHMARK_TABLE = """| Configuration | MRR | nDCG@5 | Keyword coverage | Accuracy /5 | Completeness /5 | Relevance /5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 0.8567 | 0.8717 | 98.5% | 4.80 | 4.79 | 4.48 |
| LLM reranking | 0.9285 | 0.9331 | 99.1% | 4.76 | 4.81 | 4.49 |
"""


def get_color(value: float, metric_type: str) -> str:
    """Get color based on metric value and type."""
    if metric_type == "mrr":
        if value >= MRR_GREEN:
            return "green"
        elif value >= MRR_AMBER:
            return "orange"
        else:
            return "red"
    elif metric_type == "ndcg":
        if value >= NDCG_GREEN:
            return "green"
        elif value >= NDCG_AMBER:
            return "orange"
        else:
            return "red"
    elif metric_type == "coverage":
        if value >= COVERAGE_GREEN:
            return "green"
        elif value >= COVERAGE_AMBER:
            return "orange"
        else:
            return "red"
    elif metric_type in ["accuracy", "completeness", "relevance"]:
        if value >= ANSWER_GREEN:
            return "green"
        elif value >= ANSWER_AMBER:
            return "orange"
        else:
            return "red"
    return "black"


def format_metric_html(
    label: str,
    value: float,
    metric_type: str,
    is_percentage: bool = False,
    score_format: bool = False,
) -> str:
    """Format a metric with color coding."""
    color = get_color(value, metric_type)
    if is_percentage:
        value_str = f"{value:.1f}%"
    elif score_format:
        value_str = f"{value:.2f}/5"
    else:
        value_str = f"{value:.4f}"
    return f"""
    <div style="margin: 10px 0; padding: 15px; background-color: #f5f5f5; border-radius: 8px; border-left: 5px solid {color};">
        <div style="font-size: 14px; color: #666; margin-bottom: 5px;">{label}</div>
        <div style="font-size: 28px; font-weight: bold; color: {color};">{value_str}</div>
    </div>
    """


def run_retrieval_evaluation(progress=gr.Progress()):
    """Run retrieval evaluation and yield updates."""
    total_mrr = 0.0
    total_ndcg = 0.0
    total_coverage = 0.0
    category_mrr = defaultdict(list)
    count = 0

    for test, result, prog_value in evaluate_all_retrieval():
        count += 1
        total_mrr += result.mrr
        total_ndcg += result.ndcg
        total_coverage += result.keyword_coverage

        category_mrr[test.category].append(result.mrr)

        # Update progress bar only
        progress(prog_value, desc=f"Evaluating test {count}...")

    # Calculate final averages
    avg_mrr = total_mrr / count
    avg_ndcg = total_ndcg / count
    avg_coverage = total_coverage / count

    # Create final summary metrics HTML
    final_html = f"""
    <div style="padding: 0;">
        {format_metric_html("Mean Reciprocal Rank (MRR)", avg_mrr, "mrr")}
        {format_metric_html("Normalized DCG (nDCG@5)", avg_ndcg, "ndcg")}
        {format_metric_html("Keyword Coverage", avg_coverage, "coverage", is_percentage=True)}
        <div style="margin-top: 20px; padding: 10px; background-color: #d4edda; border-radius: 5px; text-align: center; border: 1px solid #c3e6cb;">
            <span style="font-size: 14px; color: #155724; font-weight: bold;">✓ Evaluation Complete: {count} tests</span>
        </div>
    </div>
    """

    # Create final bar chart data
    category_data = []
    for category, mrr_scores in category_mrr.items():
        avg_cat_mrr = sum(mrr_scores) / len(mrr_scores)
        category_data.append({"Category": category, "Average MRR": avg_cat_mrr})

    df = pd.DataFrame(category_data)

    return final_html, df


def run_answer_evaluation(progress=gr.Progress()):
    """Run answer evaluation and yield updates (async)."""
    total_accuracy = 0.0
    total_completeness = 0.0
    total_relevance = 0.0
    category_accuracy = defaultdict(list)
    count = 0

    for test, result, prog_value in evaluate_all_answers():
        count += 1
        total_accuracy += result.accuracy
        total_completeness += result.completeness
        total_relevance += result.relevance

        category_accuracy[test.category].append(result.accuracy)

        # Update progress bar only
        progress(prog_value, desc=f"Evaluating test {count}...")

    # Calculate final averages
    avg_accuracy = total_accuracy / count
    avg_completeness = total_completeness / count
    avg_relevance = total_relevance / count

    # Create final summary metrics HTML
    final_html = f"""
    <div style="padding: 0;">
        {format_metric_html("Accuracy", avg_accuracy, "accuracy", score_format=True)}
        {format_metric_html("Completeness", avg_completeness, "completeness", score_format=True)}
        {format_metric_html("Relevance", avg_relevance, "relevance", score_format=True)}
        <div style="margin-top: 20px; padding: 10px; background-color: #d4edda; border-radius: 5px; text-align: center; border: 1px solid #c3e6cb;">
            <span style="font-size: 14px; color: #155724; font-weight: bold;">✓ Evaluation Complete: {count} tests</span>
        </div>
    </div>
    """

    # Create final bar chart data
    category_data = []
    for category, accuracy_scores in category_accuracy.items():
        avg_cat_accuracy = sum(accuracy_scores) / len(accuracy_scores)
        category_data.append({"Category": category, "Average Accuracy": avg_cat_accuracy})

    df = pd.DataFrame(category_data)

    return final_html, df


def create_evaluator():
    """Construct the Gradio evaluation app without launching a server."""
    with gr.Blocks(title="RAG Evaluation Dashboard") as app:
        gr.Markdown("# 📊 RAG Evaluation Dashboard")
        gr.Markdown("Evaluate retrieval and answer quality for the CySecurityAssist V2 RAG system.")
        gr.Markdown(
            f"**Active retrieval mode:** `{RAG_MODE}` — "
            + ("Semantic retrieval without LLM reranking." if RAG_MODE == "baseline"
               else "Semantic retrieval followed by LLM-based reranking.")
            + " Candidate retrieval target: 20; final context limit: 10. "
              "Set `RAG_MODE` and restart the process to change modes. "
              "Live evaluations use paid API calls. The recorded benchmarks below do not require evaluation calls."
        )

        # RETRIEVAL SECTION
        gr.Markdown("## 🔍 Retrieval Evaluation")

        retrieval_button = gr.Button("Run Evaluation", variant="primary", size="lg")

        with gr.Row():
            with gr.Column(scale=1):
                retrieval_metrics = gr.HTML(
                    "<div style='padding: 20px; text-align: center; color: #999;'>Click 'Run Evaluation' to start</div>"
                )

            with gr.Column(scale=1):
                retrieval_chart = gr.BarPlot(
                    x="Category",
                    y="Average MRR",
                    title="Average MRR by Category",
                    y_lim=[0, 1],
                    height=400,
                )

        # CURRENT V2 BENCHMARKS (recorded results, no API calls)
        gr.Markdown("## 📈 V2 — Baseline vs. LLM reranking")
        gr.Markdown(
            "Recorded local benchmarks (22 December 2026): 136 retrieval tests "
            "and 150 answer tests per mode. Both runs use the revised corpus, "
            "text-embedding-3-large, 1,000-character chunks, 200-character overlap, "
            "20 candidate chunks as the retrieval target and a final limit of 10. "
            "These are fixed historical measurements, not live evaluation outputs."
        )
        gr.Markdown(V2_BENCHMARK_TABLE)
        gr.BarPlot(
            value=V2_BENCHMARK_RESULTS,
            x="Configuration",
            y="MRR",
            title="V2 — Mean Reciprocal Rank by Retrieval Mode",
            y_lim=[0, 1],
            sort=V2_BENCHMARK_RESULTS["Configuration"].tolist(),
            tooltip="all",
            height=350,
        )
        gr.Markdown(
            "Reranking improved MRR by 8.38% and nDCG@5 by 7.04% relative to the "
            "baseline, with a 0.6 percentage-point increase in keyword coverage. "
            "Judge-rated accuracy decreased by 0.04/5; completeness and relevance "
            "increased by 0.02/5 and 0.01/5 respectively. These single-run results "
            "do not establish statistical significance. Retrieval metrics are "
            "keyword-based proxies; answer scores are LLM-judge ratings."
        )

        # HISTORICAL V1 BENCHMARK COMPARISON
        gr.Markdown("## V1 — Historical MRR Across RAG Iterations")

        gr.Markdown(
            "Recorded benchmark results for seven configurations on the original academic corpus (V1). "
            "V1 and V2 used different corpora and evaluation entries; their results are not a controlled comparison. "
            "Labels show embedding model | chunk size / chunk overlap. "
            "All experiments use RecursiveCharacterTextSplitter. "
            "The final bar includes LLM-based reranking."
        )

        gr.BarPlot(
            value=BENCHMARK_RESULTS,
            x="Configuration",
            y="MRR",
            title="V1 — MRR by Embedding Model, Chunk Configuration and Reranking",
            x_title="Embedding model | Chunk size / Overlap (characters) | Technique",
            y_title="MRR",
            y_lim=[0, 1],
            sort=BENCHMARK_RESULTS["Configuration"].tolist(),
            x_label_angle=-40,
            tooltip="all",
            height=500,
        )

        # ANSWERING SECTION
        gr.Markdown("## 💬 Answer Evaluation")

        answer_button = gr.Button("Run Evaluation", variant="primary", size="lg")

        with gr.Row():
            with gr.Column(scale=1):
                answer_metrics = gr.HTML(
                    "<div style='padding: 20px; text-align: center; color: #999;'>Click 'Run Evaluation' to start</div>"
                )

            with gr.Column(scale=1):
                answer_chart = gr.BarPlot(
                    x="Category",
                    y="Average Accuracy",
                    title="Average Accuracy by Category",
                    y_lim=[1, 5],
                    height=400,
                )

        # Wire up the evaluations
        retrieval_button.click(
            fn=run_retrieval_evaluation,
            outputs=[retrieval_metrics, retrieval_chart],
        )

        answer_button.click(
            fn=run_answer_evaluation,
            outputs=[answer_metrics, answer_chart],
        )

    return app


def main():
    """Launch the standalone Gradio evaluation app."""
    app = create_evaluator()
    app.launch(
        theme=gr.themes.Soft(font=["Inter", "system-ui", "sans-serif"]),
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        auth=(
            "admin",
            os.environ["EVALUATOR_PASSWORD"]
        ) if os.getenv("RENDER") else None,
    )


if __name__ == "__main__":
    main()
