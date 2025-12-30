"""
Dataset Synthesis Script for LyTOC
Generates similar exercises based on existing homework problems using AI.
"""

from datasets import load_dataset
from anthropic import Anthropic
import os
from typing import List, Dict
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def load_lytoc_dataset():
    """Load the LyTOC dataset from HuggingFace."""
    print("Loading dataset from HuggingFace...")
    dataset = load_dataset("Zecyel/LyTOC")
    return dataset['train']


def group_by_homework(dataset) -> Dict[str, List[Dict]]:
    """Group exercises by homework assignment."""
    homework_groups = {}
    for exercise in dataset:
        hw = exercise['homework']
        if hw not in homework_groups:
            homework_groups[hw] = []
        homework_groups[hw].append(exercise)
    return homework_groups


def generate_similar_exercises(homework_exercises: List[Dict], num_variations: int = 3) -> List[Dict]:
    """
    Generate similar exercises based on a homework assignment.

    Args:
        homework_exercises: List of exercises from one homework
        num_variations: Number of variations to generate per homework

    Returns:
        List of newly generated exercises
    """
    # Get credentials from environment
    base_url = os.environ.get("ANTHROPIC_BASE_URL")
    auth_token = os.environ.get("ANTHROPIC_AUTH_TOKEN")

    # Initialize client with custom base URL and auth token
    client = Anthropic(
        base_url=base_url,
        api_key=auth_token
    )

    # Prepare the prompt with all exercises from this homework
    exercises_text = "\n\n".join([
        f"Exercise {ex['exercise_number']}:\n{ex['content']}"
        for ex in homework_exercises
    ])

    homework_name = homework_exercises[0]['homework']

    prompt = f"""You are a computer science professor creating practice problems for a Theory of Computation course.

Below are exercises from {homework_name}:

{exercises_text}

Based on these exercises, generate {num_variations} NEW similar exercises that:
1. Cover similar concepts and topics
2. Have comparable difficulty levels
3. Are distinct from the original problems (not just parameter changes)
4. Follow the same mathematical rigor and style

For each new exercise, provide:
- A clear problem statement
- Appropriate mathematical notation (use LaTeX format with $...$ for inline and $$...$$ for display math)

Format your response as a JSON array with {num_variations} objects, each having:
- "content": the full problem statement
- "exercise_number": a descriptive identifier (e.g., "3a", "3b", etc.)

Return ONLY the JSON array, no additional text."""

    print(f"Generating {num_variations} variations for {homework_name}...")

    response = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=4096,
        messages=[{
            "role": "user",
            "content": prompt
        }]
    )

    # Parse the response
    response_text = response.content[0].text

    # Extract JSON from response (handle potential markdown code blocks)
    if "```json" in response_text:
        json_start = response_text.find("```json") + 7
        json_end = response_text.find("```", json_start)
        response_text = response_text[json_start:json_end].strip()
    elif "```" in response_text:
        json_start = response_text.find("```") + 3
        json_end = response_text.find("```", json_start)
        response_text = response_text[json_start:json_end].strip()

    # Use strict=False to handle control characters in JSON strings
    generated_exercises = json.loads(response_text, strict=False)

    # Add homework and full_id fields
    for exercise in generated_exercises:
        exercise['homework'] = f"{homework_name}_synthetic"
        exercise['full_id'] = f"{homework_name}_synthetic_ex{exercise['exercise_number']}"

    return generated_exercises


def synthesize_dataset(num_variations_per_hw: int = 3, output_file: str = "synthetic_dataset.json"):
    """
    Main function to synthesize the dataset.

    Args:
        num_variations_per_hw: Number of variations to generate per homework
        output_file: Path to save the synthetic dataset
    """
    # Load original dataset
    original_dataset = load_lytoc_dataset()
    print(f"Loaded {len(original_dataset)} original exercises")

    # Group by homework
    homework_groups = group_by_homework(original_dataset)
    print(f"Found {len(homework_groups)} homework assignments: {list(homework_groups.keys())}")

    # Generate synthetic exercises
    all_synthetic_exercises = []

    for hw_name, exercises in homework_groups.items():
        print(f"\nProcessing {hw_name} ({len(exercises)} exercises)...")
        try:
            synthetic = generate_similar_exercises(exercises, num_variations_per_hw)
            all_synthetic_exercises.extend(synthetic)
            print(f"Generated {len(synthetic)} synthetic exercises for {hw_name}")
        except Exception as e:
            print(f"Error generating exercises for {hw_name}: {e}")
            continue

    # Combine original and synthetic datasets
    combined_dataset = list(original_dataset) + all_synthetic_exercises

    print(f"\n{'='*60}")
    print(f"Original exercises: {len(original_dataset)}")
    print(f"Synthetic exercises: {len(all_synthetic_exercises)}")
    print(f"Total exercises: {len(combined_dataset)}")
    print(f"{'='*60}")

    # Save to file
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(combined_dataset, f, indent=2, ensure_ascii=False)

    print(f"\nDataset saved to {output_file}")

    return combined_dataset


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Synthesize LyTOC dataset with AI-generated exercises")
    parser.add_argument(
        "--variations",
        type=int,
        default=3,
        help="Number of variations to generate per homework (default: 3)"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="synthetic_dataset.json",
        help="Output file path (default: synthetic_dataset.json)"
    )

    args = parser.parse_args()

    # Check for required environment variables
    if not os.environ.get("ANTHROPIC_BASE_URL"):
        print("Error: ANTHROPIC_BASE_URL environment variable not set")
        print("Please create a .env file with your credentials (see .env.example)")
        exit(1)

    if not os.environ.get("ANTHROPIC_AUTH_TOKEN"):
        print("Error: ANTHROPIC_AUTH_TOKEN environment variable not set")
        print("Please create a .env file with your credentials (see .env.example)")
        exit(1)

    synthesize_dataset(
        num_variations_per_hw=args.variations,
        output_file=args.output
    )
