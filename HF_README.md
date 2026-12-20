---
language:
- en
license: other
license_name: MITNC-1.0
license_link: https://github.com/the-shop/mitnc/blob/main/LICENSE
size_categories:
- n<1K
task_categories:
- question-answering
- text-generation
tags:
- theory-of-computation
- computer-science
- education
- synthetic-data
- mathematics
pretty_name: LyTOC-Pro
dataset_info:
  features:
  - name: homework
    dtype: string
  - name: exercise_number
    dtype: string
  - name: content
    dtype: string
  - name: full_id
    dtype: string
  splits:
  - name: train
    num_examples: 54
---

# LyTOC-Pro: AI-Enhanced Theory of Computation Dataset

[![GitHub](https://img.shields.io/badge/GitHub-LyTOC--Pro-green)](https://github.com/Zecyel/LyTOC-Pro)

## Dataset Description

LyTOC-Pro is an expanded Theory of Computation dataset that combines the original [LyTOC dataset](https://huggingface.co/datasets/Zecyel/LyTOC) with AI-generated synthetic exercises. Using Claude Sonnet 4.5, we generate similar problems that maintain the same concepts, difficulty levels, and mathematical rigor as the original homework exercises.

### Dataset Summary

- **Total Exercises**: 54 (27 original + 27 synthetic)
- **Homework Assignments**: 9 (hw1, hw2, hw3, hw5, hw6, hw9, hw10, hw11, hw13)
- **Language**: English
- **Domain**: Theory of Computation, Formal Languages, Automata Theory
- **Format**: LaTeX mathematical notation

### Supported Tasks

- **Question Answering**: Theory of Computation problem solving
- **Text Generation**: Generating solutions to formal language problems
- **Educational**: Training models for computer science education
- **Mathematical Reasoning**: Formal proofs and mathematical arguments

## Dataset Structure

### Data Fields

- `homework` (string): Homework assignment identifier (e.g., "hw1", "hw1_synthetic")
- `exercise_number` (string): Exercise number within the homework (e.g., "3", "3a")
- `content` (string): Full problem statement with LaTeX math notation
- `full_id` (string): Unique identifier combining homework and exercise number

### Data Splits

| Split | Examples |
|-------|----------|
| train | 54       |

### Example

```json
{
  "homework": "hw1_synthetic",
  "exercise_number": "3a",
  "content": "Let $\\Sigma = \\{0, 1\\}$. Let language\n\n$$L = \\{w \\in \\{0, 1\\}^* : w \\text{ has an unequal number of 0's and 1's}\\}.$$\n\nProve $L^* = \\Sigma^*$.",
  "full_id": "hw1_synthetic_ex3a"
}
```

## Dataset Creation

### Source Data

The original exercises come from the [LyTOC dataset](https://huggingface.co/datasets/Zecyel/LyTOC), which contains homework problems from a Theory of Computation course.

### Synthetic Data Generation

Synthetic exercises are generated using Claude Sonnet 4.5 with the following process:

1. **Grouping**: Original exercises are grouped by homework assignment
2. **Prompt Engineering**: Each homework's exercises are sent to Claude with instructions to generate similar problems
3. **Quality Control**: Generated exercises maintain:
   - Similar concepts and topics
   - Comparable difficulty levels
   - Distinct problems (not just parameter changes)
   - Same mathematical rigor and notation style
4. **Metadata Addition**: Synthetic exercises are tagged with `_synthetic` suffix

### Annotations

No additional annotations are provided. The dataset consists of problem statements only, without solutions.

## Usage

### Loading the Dataset

```python
from datasets import load_dataset

# Load the full dataset
dataset = load_dataset("Zecyel/LyTOC-Pro")

# Access an exercise
exercise = dataset['train'][0]
print(f"Exercise ID: {exercise['full_id']}")
print(f"Content: {exercise['content']}")
```

### Filtering Examples

```python
# Filter by homework
hw1_exercises = [ex for ex in dataset['train'] if ex['homework'] == 'hw1']
print(f"Homework 1 has {len(hw1_exercises)} exercises")

# Filter synthetic exercises only
synthetic = [ex for ex in dataset['train'] if '_synthetic' in ex['homework']]
print(f"Synthetic exercises: {len(synthetic)}")

# Filter original exercises only
original = [ex for ex in dataset['train'] if '_synthetic' not in ex['homework']]
print(f"Original exercises: {len(original)}")
```

### Example Use Cases

**1. Training a Theory of Computation QA Model**

```python
from datasets import load_dataset

dataset = load_dataset("Zecyel/LyTOC-Pro")

# Prepare training data
for example in dataset['train']:
    problem = example['content']
    # Your training logic here
```

**2. Generating Practice Problems**

```python
import random
from datasets import load_dataset

dataset = load_dataset("Zecyel/LyTOC-Pro")

# Get random practice problem
problem = random.choice(dataset['train'])
print(f"Practice Problem ({problem['full_id']}):")
print(problem['content'])
```

**3. Curriculum Development**

```python
from datasets import load_dataset

dataset = load_dataset("Zecyel/LyTOC-Pro")

# Organize by homework for curriculum planning
homeworks = {}
for ex in dataset['train']:
    hw = ex['homework']
    if hw not in homeworks:
        homeworks[hw] = []
    homeworks[hw].append(ex)

for hw, exercises in sorted(homeworks.items()):
    print(f"{hw}: {len(exercises)} exercises")
```

## Dataset Statistics

### Distribution by Homework

| Homework | Original | Synthetic | Total |
|----------|----------|-----------|-------|
| hw1      | 3        | 3         | 6     |
| hw2      | 3        | 3         | 6     |
| hw3      | 3        | 3         | 6     |
| hw5      | 3        | 3         | 6     |
| hw6      | 3        | 3         | 6     |
| hw9      | 3        | 3         | 6     |
| hw10     | 3        | 3         | 6     |
| hw11     | 3        | 3         | 6     |
| hw13     | 3        | 3         | 6     |
| **Total**| **27**   | **27**    | **54**|

### Topics Covered

- Formal Languages and Regular Expressions
- Finite Automata (DFA, NFA)
- Context-Free Grammars
- Pushdown Automata
- Turing Machines
- Computability Theory
- Complexity Theory

## Considerations for Using the Data

### Limitations

- **No Solutions**: The dataset contains only problem statements, not solutions
- **Synthetic Quality**: While AI-generated exercises maintain quality, they may occasionally have ambiguities
- **Limited Scope**: Covers topics from a single Theory of Computation course
- **Language**: English only
- **Format**: Requires LaTeX rendering for proper mathematical notation display

### Ethical Considerations

- **Educational Use**: Intended for educational and research purposes
- **Academic Integrity**: Should not be used to complete actual homework assignments
- **AI Generation**: Users should be aware that synthetic exercises are AI-generated

## Additional Information

### Dataset Curators

- **Original Dataset**: [Zecyel/LyTOC](https://huggingface.co/datasets/Zecyel/LyTOC)
- **Synthetic Extension**: Zecyel
- **AI Model**: Claude Sonnet 4.5 (Anthropic)

### Licensing Information

This dataset is licensed under MITNC-1.0 (MIT + No Claude).

### Citation Information

```bibtex
@dataset{lytoc_pro_2025,
  title={LyTOC-Pro: AI-Enhanced Theory of Computation Dataset},
  author={Zecyel},
  year={2025},
  publisher={HuggingFace},
  url={https://huggingface.co/datasets/Zecyel/LyTOC-Pro}
}
```

### Contributions

Contributions are welcome! Please visit the [GitHub repository](https://github.com/Zecyel/LyTOC-Pro) to contribute or report issues.

### Contact

For questions or feedback, please open an issue on the [GitHub repository](https://github.com/Zecyel/LyTOC-Pro/issues).

## Acknowledgments

- Original LyTOC dataset creators
- Anthropic for Claude AI
- HuggingFace for dataset hosting
