import json
import sys
import os
from rouge_score import rouge_scorer

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def load_test_cases(path="eval/test_cases.json"):
    with open(path, "r") as f:
        return json.load(f)

def evaluate_retrieval(retriever, test_cases, k=4):
    results = {}
    for case in test_cases:
        query = case["query"]
        expected = case["expected_context"]
        retrieved_docs = retriever.retrieve(query) # returns str or list
        score = compute_hit_ratio(retrieved_docs, expected)
        results[query] = {
            "expected": expected,
            "retrieved": retrieved_docs,
            "retrieval_score": score
        }
    return results

def compute_hit_ratio(retrieved_docs, expected_context):
    # Measures the ratio of expected context chunks retrieved
    if not isinstance(retrieved_docs, list):
        retrieved_docs = [retrieved_docs]
    hit = sum(1 for doc in retrieved_docs if any(exp in doc for exp in expected_context))
    return hit / max(len(expected_context), 1)

def evaluate_generation(agent, test_cases):
    # Uses ROUGE-L metric for comparing factual answer coverage
    scorer = rouge_scorer.RougeScorer(['rougeL'], use_stemmer=True)
    results = {}
    for case in test_cases:
        query = case["query"]
        expected_answer = case["expected_answer"]
        output = agent.process_query(query)
        rouge_l = scorer.score(expected_answer, output)['rougeL'].fmeasure
        results[query] = {
            "expected_answer": expected_answer,
            "output": output,
            "rougeL": rouge_l
        }
    return results

if __name__ == "__main__":
    # Example: Load test cases and run both retrieval and generation evaluation
    from app.agents import HealthcareAgent
    from app.rag import RagRetriever
    from app.memory import PatientMemory

    test_cases = load_test_cases()
    memory = PatientMemory(data_dir="data/")
    retriever = RagRetriever(memory_db_dir="data/")
    agent = HealthcareAgent(memory, retriever)
    
    print("Evaluating Retrieval...")
    retrieval_results = evaluate_retrieval(retriever, test_cases)
    for q, r in retrieval_results.items():
        print(f"\nQuery: {q}\nScore: {r['retrieval_score']}\nRetrieved: {r['retrieved']}\nExpected: {r['expected']}")
    
    print("Evaluating Generation...")
    generation_results = evaluate_generation(agent, test_cases)
    for q, r in generation_results.items():
        print(f"\nQuery: {q}\nROUGE-L: {r['rougeL']}\nOutput: {r['output']}\nExpected: {r['expected_answer']}")
