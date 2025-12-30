"""
Upload LyTOC-Pro dataset to HuggingFace Hub
"""

import os
from pathlib import Path
from huggingface_hub import HfApi, create_repo
from datasets import Dataset
from dotenv import load_dotenv
import json

load_dotenv()


def upload_to_huggingface(repo_name, dataset_file="synthetic_dataset.json", private=False):
    """Upload synthetic dataset to HuggingFace."""

    # Check if dataset exists
    dataset_path = Path(dataset_file)
    if not dataset_path.exists():
        print(f"Error: Dataset not found at {dataset_file}")
        print("Run synthesize_dataset.py first to generate the dataset.")
        return

    # Get HuggingFace token
    token = os.getenv("HF_TOKEN")
    if not token:
        print("Error: HF_TOKEN not found in .env file")
        print("Please add HF_TOKEN=your-token to your .env file")
        return

    # Initialize HF API
    api = HfApi(token=token)

    # Create repository
    print(f"Creating repository: {repo_name}")
    try:
        repo_url = create_repo(
            repo_id=repo_name,
            repo_type="dataset",
            private=private,
            exist_ok=True,
            token=token
        )
        print(f"Repository created/found: {repo_url}")
    except Exception as e:
        print(f"Error creating repository: {e}")
        return

    # Load dataset from JSON
    print(f"Loading dataset from {dataset_file}...")
    with open(dataset_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    print(f"Loaded {len(data)} exercises")

    # Convert to HuggingFace Dataset format
    print("Converting to HuggingFace Dataset format...")
    dataset = Dataset.from_list(data)

    # Create train split
    from datasets import DatasetDict
    dataset_dict = DatasetDict({
        "train": dataset
    })

    # Save locally in HuggingFace format (creates .arrow files)
    local_dataset_path = "hf_dataset"
    print(f"Saving dataset locally to {local_dataset_path}...")
    dataset_dict.save_to_disk(local_dataset_path)
    print(f"✓ Dataset saved with .arrow files")

    # Upload dataset
    print("Uploading dataset to HuggingFace...")
    try:
        dataset_dict.push_to_hub(
            repo_id=repo_name,
            token=token,
            private=private
        )
        print(f"✓ Dataset uploaded successfully!")
        print(f"View at: https://huggingface.co/datasets/{repo_name}")
    except Exception as e:
        print(f"Error uploading dataset: {e}")
        return

    # Upload additional files
    print("\nUploading additional files...")
    files_to_upload = [
        ("HF_README.md", "README.md"),  # Upload HF_README.md as README.md
        (dataset_file, "dataset.json"),  # Upload the JSON file
    ]

    for local_path, repo_path in files_to_upload:
        if Path(local_path).exists():
            try:
                api.upload_file(
                    path_or_fileobj=local_path,
                    path_in_repo=repo_path,
                    repo_id=repo_name,
                    repo_type="dataset",
                    token=token
                )
                print(f"✓ Uploaded {local_path} as {repo_path}")
            except Exception as e:
                print(f"✗ Error uploading {local_path}: {e}")
        else:
            print(f"⚠ Skipping {local_path} (not found)")

    print(f"\n{'='*60}")
    print(f"Upload complete!")
    print(f"Dataset URL: https://huggingface.co/datasets/{repo_name}")
    print(f"{'='*60}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python upload_to_hf.py <username/repo-name> [--private] [--dataset-file FILE]")
        print("Example: python upload_to_hf.py Zecyel/LyTOC-Pro")
        print("Example: python upload_to_hf.py Zecyel/LyTOC-Pro --dataset-file my_dataset.json")
        sys.exit(1)

    repo_name = sys.argv[1]
    private = "--private" in sys.argv

    # Check for custom dataset file
    dataset_file = "synthetic_dataset.json"
    if "--dataset-file" in sys.argv:
        idx = sys.argv.index("--dataset-file")
        if idx + 1 < len(sys.argv):
            dataset_file = sys.argv[idx + 1]

    upload_to_huggingface(repo_name, dataset_file, private)
