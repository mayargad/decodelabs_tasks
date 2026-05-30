# AI Recommendation System - Tech Stack Recommender
# DecodeLabs Industrial Training | Batch 2026
# Developer: Mayar Yasser

# VERSION 1: Simple Matching (Basic)

def recommend_simple(user_skills, job_data):
    print("\n--- VERSION 1: Simple Matching ---")
    scores = {}
    for job, skills in job_data.items():
        match = len(set(user_skills) & set(skills))
        scores[job] = match
    top3 = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:3]
    for i, (job, score) in enumerate(top3, 1):
        print(f"{i}. {job} — {score} matching skills")


# VERSION 2: TF-IDF + Cosine Similarity (Upgraded)

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_tfidf(user_skills, csv_path='raw_skills.csv'):
    print("\n--- VERSION 2: TF-IDF + Cosine Similarity ---")

    # Load dataset
    df = pd.read_csv(csv_path)

    # Add user profile
    user_profile = ' '.join(user_skills)
    all_texts = df['skills'].tolist() + [user_profile]

    # TF-IDF Vectorization
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(all_texts)

    # Cosine Similarity
    user_vector = tfidf_matrix[-1]
    job_vectors = tfidf_matrix[:-1]
    scores = cosine_similarity(user_vector, job_vectors)[0]

    # Sort & Filter Top 3
    df['score'] = scores
    top3 = df.sort_values('score', ascending=False).head(3)

    for i, row in enumerate(top3.itertuples(), 1):
        print(f"{i}. {row.job_role} — Match: {row.score:.0%}")


# MAIN

def main():
    # Job data for Version 1
    job_data = {
        'Data Scientist': ['python', 'machine_learning', 'sql', 'statistics'],
        'ML Engineer': ['python', 'machine_learning', 'deep_learning', 'tensorflow'],
        'Backend Developer': ['python', 'java', 'sql', 'apis', 'docker'],
        'Frontend Developer': ['javascript', 'react', 'html', 'css'],
        'DevOps Engineer': ['docker', 'kubernetes', 'aws', 'automation'],
        'Data Analyst': ['sql', 'excel', 'statistics', 'visualization'],
        'Cloud Architect': ['aws', 'azure', 'cloud', 'docker'],
        'Cybersecurity Engineer': ['networking', 'security', 'linux', 'python'],
        'Mobile Developer': ['flutter', 'dart', 'java', 'kotlin'],
        'AI Researcher': ['python', 'deep_learning', 'mathematics', 'pytorch']
    }

    print("=" * 45)
    print("  DecodeLabs Tech Stack Recommender 🚀")
    print("  Developer: Mayar Yasser")
    print("=" * 45)

    print("\nEnter 3 skills (separated by commas):")
    print("Example: python, machine_learning, sql")
    user_input = input("Your skills: ")

    user_skills = [s.strip().lower().replace(" ", "_")
                   for s in user_input.split(",")]

    print(f"\n✅ Skills detected: {user_skills}")

    # Run both versions
    recommend_simple(user_skills, job_data)
    recommend_tfidf(user_skills)

    print("\n" + "=" * 45)
    print("Recommendation complete! — Mayar Yasser")
    print("=" * 45)


if __name__ == "__main__":
    main()
    