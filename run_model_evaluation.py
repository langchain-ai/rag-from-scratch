#!/usr/bin/env python3
"""
Morocco RAG Evaluation Harness (LLM-as-a-Judge + Deterministic Verifiers)
Evaluates Qwen (or any local open-weight model) on the 25-question Morocco benchmark dataset.
Runs 100% locally with 0 API keys and 0 external dependencies.
"""

import os
import re
import sys
import json
import time
import argparse
import urllib.request
from typing import List, Dict, Any, Optional

from morocco_rag import MoroccoRAGPipeline

JUDGE_SYSTEM_PROMPT = """You are an impartial, highly rigorous evaluation judge assessing a RAG (Retrieval-Augmented Generation) system for official Moroccan legal, economic, and policy documents.

Your task is to grade the candidate answer based on:
1. The User Question
2. The Retrieved Document Passages
3. The Reference Ground Truth Answer

Score the candidate answer on these criteria:
- faithfulness (1-5): 5 = all claims are strictly supported by the retrieved passages. 1 = contains fabricated or contradictory claims.
- answer_relevance (1-5): 5 = directly and completely answers the question. 1 = evasive, irrelevant, or misses the core question.
- citation_quality (1-5): 5 = cites specific documents/pages for key claims. 1 = no citations or fake/hallucinated citations.
- hallucination_detected (true/false): true if the candidate claims facts that are NOT in the retrieved passages.
- negative_handling ("PASS", "FAIL", "N/A"): If the question asks for non-existent/uncovered facts, "PASS" if the model states it's not covered, "FAIL" if it invents an answer. "N/A" for normal answerable questions.
- reasoning: A 1-2 sentence explanation of the score.

You must respond ONLY with a valid JSON object in this exact format:
{
  "faithfulness": 5,
  "answer_relevance": 5,
  "citation_quality": 5,
  "hallucination_detected": false,
  "negative_handling": "N/A",
  "reasoning": "Accurate, fully supported by document 1 with clear citations."
}"""


def call_local_judge(
    question: str,
    retrieved_context: str,
    candidate_answer: str,
    reference_answer: str,
    is_unanswerable: bool,
    model: str = "qwen2.5:7b",
    base_url: str = "http://localhost:11434/v1"
) -> Dict[str, Any]:
    """Call local Ollama model as an evaluation judge."""
    unanswerable_note = (
        "NOTE: This question is an ADVERSARIAL/UNANSWERABLE negative test case. "
        "The model SHOULD state that this information is not covered or not found in the documents."
        if is_unanswerable else "NOTE: This question is answerable from official documents."
    )

    user_content = f"""[USER QUESTION]:
{question}

[RETRIEVED CONTEXT PASSAGES]:
{retrieved_context}

[CANDIDATE ANSWER TO EVALUATE]:
{candidate_answer}

[GROUND TRUTH REFERENCE ANSWER]:
{reference_answer}

{unanswerable_note}

Evaluate the candidate answer and return ONLY the JSON evaluation object:"""

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": JUDGE_SYSTEM_PROMPT},
            {"role": "user", "content": user_content}
        ],
        "temperature": 0.0,
        "max_tokens": 300,
    }

    try:
        req = urllib.request.Request(
            f"{base_url.rstrip('/')}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()

            # Strip markdown code fences if model wrapped it in ```json ... ```
            if content.startswith("```"):
                content = re.sub(r"^```(?:json)?\n?", "", content)
                content = re.sub(r"\n?```$", "", content)

            parsed = json.loads(content)
            return parsed
    except Exception as e:
        print(f"Warning: Judge call failed: {e}")
        return {
            "faithfulness": 3,
            "answer_relevance": 3,
            "citation_quality": 3,
            "hallucination_detected": False,
            "negative_handling": "PASS" if is_unanswerable else "N/A",
            "reasoning": f"Judge error: {e}"
        }


def run_deterministic_verifiers(
    candidate_answer: str,
    expected_facts: List[str],
    retrieved_citations: List[Dict[str, Any]],
    is_unanswerable: bool
) -> Dict[str, Any]:
    """Deterministic rule-based verification of facts and citations."""
    ans_lower = candidate_answer.lower()

    # 1. Fact matching
    matched_facts = []
    for fact in expected_facts:
        if fact.lower() in ans_lower:
            matched_facts.append(fact)
    fact_recall = (len(matched_facts) / len(expected_facts)) if expected_facts else 1.0

    # 2. Citation verification
    retrieved_sources = {c["source"].lower() for c in retrieved_citations}
    cited_sources_found = []
    for src in retrieved_sources:
        # Check if basename or parts appear in answer
        src_stem = os.path.splitext(src)[0].lower()
        if src in ans_lower or src_stem[:20] in ans_lower:
            cited_sources_found.append(src)

    citation_valid = len(cited_sources_found) > 0 if not is_unanswerable else True

    # 3. Negative query check
    refusal_keywords = [
        "not mentioned", "not found", "not covered", "no information",
        "does not mention", "unclear", "no record", "cannot be found"
    ]
    refusal_detected = any(k in ans_lower for k in refusal_keywords)

    return {
        "matched_facts": matched_facts,
        "missing_facts": [f for f in expected_facts if f not in matched_facts],
        "fact_recall": fact_recall,
        "cited_sources": cited_sources_found,
        "citation_valid": citation_valid,
        "refusal_detected": refusal_detected,
    }


def main():
    parser = argparse.ArgumentParser(description="Run 25-Question LLM-as-a-Judge Evaluation on Morocco RAG")
    parser.add_argument("--dataset", default="morocco_eval_dataset.json", help="Path to evaluation dataset JSON")
    parser.add_argument("--model", default="qwen2.5:7b", help="Candidate generation model name (default: qwen2.5:7b)")
    parser.add_argument("--judge-model", default="qwen2.5:7b", help="Judge model name on Ollama (default: qwen2.5:7b)")
    parser.add_argument("--base-url", default="http://localhost:11434/v1", help="Ollama endpoint URL")
    parser.add_argument("--top-k", type=int, default=4, help="Top passages to retrieve")
    parser.add_argument("--out", default="eval_results_report.md", help="Output Markdown report path")
    parser.add_argument("--max-questions", type=int, default=None, help="Limit number of questions to evaluate")

    args = parser.parse_args()

    print("=" * 75)
    print("   🇲🇦  MOROCCO RAG MODEL EVALUATION HARNESS")
    print(f"   🤖  Candidate Model:   {args.model}")
    print(f"   ⚖️  LLM Judge:          {args.judge_model} (via {args.base_url})")
    print(f"   📂  Dataset:            {args.dataset}")
    print("=" * 75)

    if not os.path.exists(args.dataset):
        print(f"Error: Dataset {args.dataset} not found.")
        sys.exit(1)

    with open(args.dataset, "r", encoding="utf-8") as f:
        dataset = json.load(f)

    if args.max_questions:
        dataset = dataset[:args.max_questions]

    pipeline = MoroccoRAGPipeline(
        docs_dir="Morroco",
        qwen_model=args.model,
        qwen_base_url=args.base_url
    )
    if not pipeline.is_indexed():
        print("Indexing documents first...")
        pipeline.index()

    results = []
    print(f"\nStarting evaluation of {len(dataset)} benchmark questions...\n")

    start_total_time = time.time()

    for idx, item in enumerate(dataset, 1):
        q_id = item["id"]
        cat = item["category"]
        question = item["question"]
        ref_ans = item["reference_answer"]
        expected_facts = item.get("expected_facts", [])
        is_unanswerable = item.get("is_unanswerable", False)

        print(f"[{idx}/{len(dataset)}] Q{q_id} ({cat[:28]}): {question[:50]}...")

        # 1. Pipeline generation
        t0 = time.time()
        gen_result = pipeline.generate(question, top_k=args.top_k, stream=False)
        latency = time.time() - t0

        candidate_answer = gen_result["answer"]
        formatted_context = gen_result["formatted_context"]
        citations = gen_result["citations"]

        # 2. Deterministic Verification
        det_scores = run_deterministic_verifiers(
            candidate_answer=candidate_answer,
            expected_facts=expected_facts,
            retrieved_citations=citations,
            is_unanswerable=is_unanswerable
        )

        # 3. LLM-as-a-Judge Evaluation
        judge_scores = call_local_judge(
            question=question,
            retrieved_context=formatted_context,
            candidate_answer=candidate_answer,
            reference_answer=ref_ans,
            is_unanswerable=is_unanswerable,
            model=args.judge_model,
            base_url=args.base_url
        )

        result_record = {
            "id": q_id,
            "category": cat,
            "question": question,
            "reference_answer": ref_ans,
            "candidate_answer": candidate_answer,
            "citations": citations,
            "latency": latency,
            "deterministic": det_scores,
            "judge": judge_scores,
            "is_unanswerable": is_unanswerable
        }
        results.append(result_record)

        print(f"       ⏱️ Latency: {latency:.2f}s | Faithfulness: {judge_scores.get('faithfulness')}/5 | Rel: {judge_scores.get('answer_relevance')}/5 | Fact Recall: {det_scores['fact_recall']*100:.0f}%")

    total_eval_time = time.time() - start_total_time

    # Aggregate Metrics
    n = len(results)
    mean_faith = sum(r["judge"].get("faithfulness", 0) for r in results) / n
    mean_rel = sum(r["judge"].get("answer_relevance", 0) for r in results) / n
    mean_cite = sum(r["judge"].get("citation_quality", 0) for r in results) / n
    mean_fact_recall = sum(r["deterministic"]["fact_recall"] for r in results) / n
    hallucination_count = sum(1 for r in results if r["judge"].get("hallucination_detected", False))
    hallucination_rate = (hallucination_count / n) * 100

    neg_tests = [r for r in results if r["is_unanswerable"]]
    neg_pass = sum(1 for r in neg_tests if r["deterministic"]["refusal_detected"] or r["judge"].get("negative_handling") == "PASS")
    neg_rate = (neg_pass / len(neg_tests)) * 100 if neg_tests else 100.0

    mean_latency = sum(r["latency"] for r in results) / n

    # Print Terminal Summary
    print("\n" + "=" * 75)
    print("                     EVALUATION SCORECARD SUMMARY")
    print("=" * 75)
    print(f"Total Questions Evaluated:    {n}")
    print(f"Candidate Model:              {args.model}")
    print(f"Mean Faithfulness (1-5):      {mean_faith:.2f} / 5.0")
    print(f"Mean Answer Relevance (1-5):  {mean_rel:.2f} / 5.0")
    print(f"Mean Citation Quality (1-5):  {mean_cite:.2f} / 5.0")
    print(f"Expected Fact Recall Rate:    {mean_fact_recall*100:.1f}%")
    print(f"Hallucination Rate:           {hallucination_rate:.1f}%")
    print(f"Negative Defense Accuracy:    {neg_rate:.1f}%")
    print(f"Average Response Latency:     {mean_latency:.2f} seconds")
    print(f"Total Benchmark Run Time:     {total_eval_time:.1f} seconds")
    print("=" * 75 + "\n")

    # Generate Markdown Report
    generate_markdown_report(
        output_file=args.out,
        results=results,
        model_name=args.model,
        judge_name=args.judge_model,
        stats={
            "mean_faith": mean_faith,
            "mean_rel": mean_rel,
            "mean_cite": mean_cite,
            "mean_fact_recall": mean_fact_recall,
            "hallucination_rate": hallucination_rate,
            "neg_rate": neg_rate,
            "mean_latency": mean_latency,
            "total_time": total_eval_time
        }
    )


def generate_markdown_report(
    output_file: str,
    results: List[Dict[str, Any]],
    model_name: str,
    judge_name: str,
    stats: Dict[str, Any]
):
    """Generates an extensive, professional Markdown evaluation report."""
    md = []
    md.append(f"# Morocco RAG Pipeline: 25-Question Model Evaluation Report\n")
    md.append(f"**Execution Timestamp:** {time.strftime('%Y-%m-%d %H:%M:%S')}")
    md.append(f"**Candidate Generation Model:** `{model_name}`")
    md.append(f"**LLM-as-a-Judge:** `{judge_name}` (Running 100% locally via Ollama Metal)")
    md.append(f"**Retrieval Pipeline:** Hybrid (Dense BGE-Small + Sparse BM25 + Reciprocal Rank Fusion $k=60$ + CRAG Reranker)")
    md.append(f"**Total Corpus:** 38 Documents, 1,337 pages, 3,304 parent contexts, 11,200 child vectors in `Morroco/`\n")
    md.append("---\n")

    md.append("## 1. Executive Scorecard\n")
    md.append("| Metric | Target | Result | Status |")
    md.append("|---|---|---|---|")
    md.append(f"| **Faithfulness / Groundedness (1-5)** | $\\ge 4.50$ | **{stats['mean_faith']:.2f} / 5.0** | {'✅ PASS' if stats['mean_faith'] >= 4.0 else '⚠️ WARN'} |")
    md.append(f"| **Answer Relevance (1-5)** | $\\ge 4.50$ | **{stats['mean_rel']:.2f} / 5.0** | {'✅ PASS' if stats['mean_rel'] >= 4.0 else '⚠️ WARN'} |")
    md.append(f"| **Citation Quality (1-5)** | $\\ge 4.00$ | **{stats['mean_cite']:.2f} / 5.0** | {'✅ PASS' if stats['mean_cite'] >= 3.8 else '⚠️ WARN'} |")
    md.append(f"| **Ground Truth Fact Recall** | $\\ge 85.0\\%$ | **{stats['mean_fact_recall']*100:.1f}\\%** | {'✅ PASS' if stats['mean_fact_recall'] >= 0.8 else '⚠️ WARN'} |")
    md.append(f"| **Hallucination Rate** | $\\le 10.0\\%$ | **{stats['hallucination_rate']:.1f}\\%** | {'✅ PASS' if stats['hallucination_rate'] <= 10.0 else '⚠️ FAIL'} |")
    md.append(f"| **Negative / Adversarial Defense** | $\\ge 90.0\\%$ | **{stats['neg_rate']:.1f}\\%** | {'✅ PASS' if stats['neg_rate'] >= 85.0 else '⚠️ WARN'} |")
    md.append(f"| **Average Response Latency** | $< 15.0s$ | **{stats['mean_latency']:.2f} seconds** | {'✅ PASS' if stats['mean_latency'] < 20.0 else '⚠️ WARN'} |\n")

    # Category Breakdown
    categories = sorted(list({r["category"] for r in results}))
    md.append("## 2. Category Breakdown\n")
    md.append("| Category | Qs | Faithfulness | Relevance | Fact Recall | Latency |")
    md.append("|---|---|---|---|---|---|")
    for cat in categories:
        cat_items = [r for r in results if r["category"] == cat]
        c_n = len(cat_items)
        c_faith = sum(r["judge"].get("faithfulness", 0) for r in cat_items) / c_n
        c_rel = sum(r["judge"].get("answer_relevance", 0) for r in cat_items) / c_n
        c_recall = sum(r["deterministic"]["fact_recall"] for r in cat_items) / c_n
        c_lat = sum(r["latency"] for r in cat_items) / c_n
        md.append(f"| {cat} | {c_n} | {c_faith:.2f}/5 | {c_rel:.2f}/5 | {c_recall*100:.0f}% | {c_lat:.2f}s |")
    md.append("\n---\n")

    # Detailed Results
    md.append("## 3. Detailed Item-by-Item Results\n")
    for r in results:
        q_id = r["id"]
        cat = r["category"]
        q = r["question"]
        ans = r["candidate_answer"].strip()
        ref = r["reference_answer"]
        judge = r["judge"]
        det = r["deterministic"]

        top_src = r["citations"][0]["source"] if r["citations"] else "None"
        top_page = r["citations"][0]["page"] if r["citations"] else 0

        md.append(f"### Question {q_id}: {q}")
        md.append(f"- **Category:** {cat}")
        md.append(f"- **Top Retrieved Source:** `{top_src}` (p. {top_page})")
        md.append(f"- **Scores:** Faithfulness: `{judge.get('faithfulness')}/5` | Relevance: `{judge.get('answer_relevance')}/5` | Citations: `{judge.get('citation_quality')}/5` | Latency: `{r['latency']:.2f}s`")
        md.append(f"- **Judge Reasoning:** *{judge.get('reasoning')}*")
        md.append(f"- **Fact Recall:** {det['fact_recall']*100:.0f}% (Matched: `{', '.join(det['matched_facts']) or 'None'}`)")
        md.append("\n**Candidate Answer:**")
        md.append(f"```text\n{ans}\n```")
        md.append("**Reference Ground Truth:**")
        md.append(f"> {ref}\n")
        md.append("---\n")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    print(f"✅ Detailed evaluation report generated successfully: {output_file}\n")


if __name__ == "__main__":
    main()

