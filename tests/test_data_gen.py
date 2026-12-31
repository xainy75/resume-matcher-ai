
import hashlib

from matcher.data_gen import generate_dataset

def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def test_seed_42_produces_identical_outputs(tmp_path):
    first_dir = tmp_path / "first"
    second_dir = tmp_path / "second"

    first = generate_dataset(seed=42, output_dir=first_dir)
    second = generate_dataset(seed=42, output_dir=second_dir)

    assert first["candidates"] == 300
    assert first["jobs"] == 60
    assert first["outcomes"] == 1200

    for filename in [
        "candidates.jsonl",
        "jobs.jsonl",
        "outcomes.jsonl",
    ]:
        assert file_hash(first_dir / filename) == file_hash(
            second_dir / filename
        )

def test_different_seeds_produce_different_outputs(tmp_path):
    first_dir = tmp_path / "seed42"
    second_dir = tmp_path / "seed99"

    generate_dataset(seed=42, output_dir=first_dir)
    generate_dataset(seed=99, output_dir=second_dir)

    assert file_hash(first_dir / "candidates.jsonl") != (
        file_hash(second_dir / "candidates.jsonl")
    )
