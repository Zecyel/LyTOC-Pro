# LyTOC-Pro: AI-Enhanced Theory of Computation Dataset

[![Dataset](https://img.shields.io/badge/🤗%20Dataset-LyTOC--Pro-blue)](https://huggingface.co/datasets/Zecyel/LyTOC-Pro)
[![GitHub](https://img.shields.io/badge/GitHub-LyTOC--Pro-green)](https://github.com/Zecyel/LyTOC-Pro)
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

An expanded Theory of Computation dataset that synthesizes additional exercises using AI, based on the original [LyTOC dataset](https://huggingface.co/datasets/Zecyel/LyTOC).

## Overview

LyTOC-Pro uses Claude AI to generate similar exercises based on existing homework problems, creating a larger and more diverse training dataset for Theory of Computation problems. The synthetic exercises maintain the same concepts, difficulty levels, and mathematical rigor as the original problems.

## Features

- **AI-Powered Generation**: Uses Claude Sonnet 4.5 to generate high-quality synthetic exercises
- **Concept Preservation**: Generated exercises cover the same topics as original problems
- **Scalable**: Easily generate multiple variations per homework assignment
- **HuggingFace Integration**: Direct upload to HuggingFace Hub with proper formatting
- **Flexible Configuration**: Customizable number of variations and output formats

## Installation

```bash
git clone https://github.com/Zecyel/LyTOC-Pro.git
cd LyTOC-Pro
pip install -r requirements.txt
```

## Setup

1. Create a `.env` file from the example:

```bash
cp .env.example .env
```

2. Edit `.env` and add your credentials:

```env
ANTHROPIC_BASE_URL=your-anthropic-base-url
ANTHROPIC_AUTH_TOKEN=your-auth-token-here
HF_TOKEN=your-huggingface-token  # For uploading to HuggingFace
```

## Usage

### Generate Synthetic Dataset

Generate 3 variations per homework (default):

```bash
python synthesize_dataset.py
```

Generate custom number of variations:

```bash
python synthesize_dataset.py --variations 5 --output expanded_lytoc.json
```

### Upload to HuggingFace

After generating the dataset, upload it to HuggingFace Hub:

```bash
python upload_to_hf.py Zecyel/LyTOC-Pro
```

With custom dataset file:

```bash
python upload_to_hf.py Zecyel/LyTOC-Pro --dataset-file my_dataset.json
```

For private repository:

```bash
python upload_to_hf.py Zecyel/LyTOC-Pro --private
```

## Dataset Format

Each exercise in the dataset has the following structure:

```json
{
  "homework": "hw1_synthetic",
  "exercise_number": "3a",
  "content": "Let $\\Sigma = \\{0, 1\\}$. Prove that...",
  "full_id": "hw1_synthetic_ex3a"
}
```

- **homework**: Homework identifier (original or `*_synthetic`)
- **exercise_number**: Exercise number within the homework
- **content**: Full problem statement with LaTeX math notation
- **full_id**: Unique identifier combining homework and exercise number

## Loading the Dataset

### From HuggingFace Hub

```python
from datasets import load_dataset

# Load the dataset
dataset = load_dataset("Zecyel/LyTOC-Pro")

# Access exercises
exercise = dataset['train'][0]
print(f"Exercise ID: {exercise['full_id']}")
print(f"Content: {exercise['content']}")

# Filter by homework
hw1_exercises = [ex for ex in dataset['train'] if ex['homework'] == 'hw1']
print(f"Homework 1 has {len(hw1_exercises)} exercises")
```

### From Local JSON

```python
import json

with open('synthetic_dataset.json', 'r') as f:
    dataset = json.load(f)

# Filter synthetic exercises
synthetic = [ex for ex in dataset if '_synthetic' in ex['homework']]
print(f"Generated {len(synthetic)} synthetic exercises")
```

## How It Works

1. **Load Original Dataset**: Fetches the LyTOC dataset from HuggingFace
2. **Group by Homework**: Organizes exercises by homework assignment
3. **AI Generation**: For each homework, Claude AI generates similar problems
4. **Metadata Addition**: Adds appropriate homework and ID fields
5. **Dataset Combination**: Merges original and synthetic exercises
6. **Export**: Saves to JSON and HuggingFace format (.arrow files)

## Project Structure

```
LyTOC-Pro/
├── synthesize_dataset.py    # Main synthesis script
├── upload_to_hf.py          # HuggingFace upload script
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── README.md               # This file (GitHub)
├── HF_README.md           # HuggingFace dataset card
└── hf_dataset/            # Generated HuggingFace dataset with .arrow files
```

## Dataset Statistics

The original LyTOC dataset contains 27 exercises across 9 homework assignments. With the default 3 variations per homework, LyTOC-Pro generates approximately 27 additional synthetic exercises, effectively doubling the dataset size.

## Citation

If you use this dataset in your research, please cite:

```bibtex
@dataset{lytoc_pro_2025,
  title={LyTOC-Pro: AI-Enhanced Theory of Computation Dataset},
  author={Zecyel},
  year={2025},
  publisher={HuggingFace},
  url={https://huggingface.co/datasets/Zecyel/LyTOC-Pro}
}
```

## License

This project is licensed under MITNC-1.0 (MIT + No Claude) - see the LICENSE file for details.

## Acknowledgments

- Original LyTOC dataset: [Zecyel/LyTOC](https://huggingface.co/datasets/Zecyel/LyTOC)
- AI generation powered by Claude Sonnet 4.5 (Anthropic)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Issues

If you encounter any problems or have suggestions, please open an issue on [GitHub](https://github.com/Zecyel/LyTOC-Pro/issues).

