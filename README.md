# LyTOC Dataset Synthesis

This project synthesizes an expanded dataset based on the [Zecyel/LyTOC](https://huggingface.co/datasets/Zecyel/LyTOC) dataset by generating similar exercises using AI.

## Overview

The synthesis script takes existing homework exercises from the LyTOC dataset and uses Claude AI to generate similar problems covering the same concepts and difficulty levels. This creates a larger training dataset for Theory of Computation problems.

## Installation

```bash
pip install -r requirements.txt
```

## Setup

Create a `.env` file in the project root (copy from `.env.example`):

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```
ANTHROPIC_BASE_URL=http://heibai.nat300.top
ANTHROPIC_AUTH_TOKEN=your-auth-token-here
```

## Usage

### Basic Usage

Generate 3 variations per homework (default):

```bash
python synthesize_dataset.py
```

### Custom Number of Variations

Generate 5 variations per homework:

```bash
python synthesize_dataset.py --variations 5
```

### Custom Output File

Specify a custom output file:

```bash
python synthesize_dataset.py --output my_dataset.json
```

### Combined Options

```bash
python synthesize_dataset.py --variations 5 --output expanded_lytoc.json
```

## Output Format

The script generates a JSON file containing both original and synthetic exercises. Each exercise has the following structure:

```json
{
  "homework": "hw1_synthetic",
  "exercise_number": "3a",
  "content": "Problem statement with LaTeX math...",
  "full_id": "hw1_synthetic_ex3a"
}
```

Synthetic exercises are marked with `_synthetic` suffix in the homework field.

## How It Works

1. Loads the original LyTOC dataset from HuggingFace
2. Groups exercises by homework assignment
3. For each homework, sends all exercises to Claude AI with instructions to generate similar problems
4. Parses the AI-generated exercises and adds appropriate metadata
5. Combines original and synthetic exercises into a single dataset
6. Saves the expanded dataset to a JSON file

## Example

```python
from datasets import load_dataset
import json

# Load the synthetic dataset
with open('synthetic_dataset.json', 'r') as f:
    dataset = json.load(f)

# Filter synthetic exercises
synthetic = [ex for ex in dataset if '_synthetic' in ex['homework']]
print(f"Generated {len(synthetic)} synthetic exercises")

# Filter by original homework
hw1_synthetic = [ex for ex in dataset if ex['homework'] == 'hw1_synthetic']
print(f"HW1 synthetic exercises: {len(hw1_synthetic)}")
```

## Notes

- The script uses Claude Sonnet 4.5 for generation
- Generation may take several minutes depending on the number of homeworks and variations
- API costs will vary based on the number of exercises generated
- The script handles errors gracefully and continues if generation fails for a specific homework
