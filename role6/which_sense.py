"""Which sense does the fusion model rely on?

Compare the fused prediction with the same test example after the camera input
is removed and after the touch input is removed. That is the test-time version
of modality dropout: one input is replaced by the blank role 3 used in training
(zeros, unless role 3 blanked the image before normalisation), and the other
input is left as it was.

There is no prediction file in the project yet. This script only counts rows it
is given. It does not train a model and it does not fill in results.

Expected CSV columns:

    example_id, y_true, pred_both, pred_no_camera, pred_no_touch

Optional column ``condition`` (clean, dark, blur, occlusion, touch_missing, …).
Rows are summarised once per condition. Labels are material names, spelled the
same way in every column.

``pred_no_camera`` is the prediction with the camera branch blank and touch
kept. ``pred_no_touch`` is the prediction with the touch branch blank and the
camera kept.

Among examples the fused model gets right:

    camera_necessary   right with touch removed, wrong with camera removed
    touch_necessary    right with camera removed, wrong with touch removed
    either_sufficient  right with either input alone
    both_required      right only when both inputs are present

Examples the fused model gets wrong are counted as ``fusion_wrong`` and left
out of those four shares.

Image size and seed belong to roles 2 and 3. ResNet-18’s ImageNet size is 224.
This counting script does not read images, so it does not apply a seed.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path


REQUIRED_COLUMNS = (
    "example_id",
    "y_true",
    "pred_both",
    "pred_no_camera",
    "pred_no_touch",
)
RELIANCE_BUCKETS = (
    "camera_necessary",
    "touch_necessary",
    "either_sufficient",
    "both_required",
)
# ImageNet ResNet-18 input. Roles 2 and 3 confirm this before the model path is used.
IMAGE_SIZE = 224


def load_predictions(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"{path} has no header row")
        fields = [name.strip() for name in reader.fieldnames]
        missing = [name for name in REQUIRED_COLUMNS if name not in fields]
        if missing:
            raise ValueError(
                f"{path} is missing columns: {', '.join(missing)}. "
                f"Need {', '.join(REQUIRED_COLUMNS)}."
            )
        rows = []
        for raw in reader:
            row = {key.strip(): (value or "").strip() for key, value in raw.items() if key}
            if not row.get("example_id"):
                continue
            rows.append(row)
    if not rows:
        raise ValueError(f"{path} has a header but no prediction rows")
    return rows


def accuracy(y_true: list[str], y_pred: list[str]) -> float:
    if not y_true:
        return 0.0
    correct = sum(true == pred for true, pred in zip(y_true, y_pred))
    return correct / len(y_true)


def macro_f1(y_true: list[str], y_pred: list[str]) -> float:
    """Unweighted mean of per-class F1, over classes present in y_true."""
    labels = sorted(set(y_true))
    if not labels:
        return 0.0
    scores = []
    for label in labels:
        tp = sum(true == label and pred == label for true, pred in zip(y_true, y_pred))
        fp = sum(true != label and pred == label for true, pred in zip(y_true, y_pred))
        fn = sum(true == label and pred != label for true, pred in zip(y_true, y_pred))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        scores.append(
            2 * precision * recall / (precision + recall) if precision + recall else 0.0
        )
    return sum(scores) / len(scores)


def reliance(row: dict[str, str]) -> str:
    both_right = row["pred_both"] == row["y_true"]
    camera_kept_right = row["pred_no_touch"] == row["y_true"]
    touch_kept_right = row["pred_no_camera"] == row["y_true"]
    if not both_right:
        return "fusion_wrong"
    if camera_kept_right and touch_kept_right:
        return "either_sufficient"
    if camera_kept_right and not touch_kept_right:
        return "camera_necessary"
    if touch_kept_right and not camera_kept_right:
        return "touch_necessary"
    return "both_required"


def summarise(rows: list[dict[str, str]]) -> dict:
    y_true = [row["y_true"] for row in rows]
    buckets = {name: 0 for name in (*RELIANCE_BUCKETS, "fusion_wrong")}
    for row in rows:
        buckets[reliance(row)] += 1
    fusion_right = sum(buckets[name] for name in RELIANCE_BUCKETS)
    shares = {
        name: (buckets[name] / fusion_right if fusion_right else 0.0)
        for name in RELIANCE_BUCKETS
    }
    return {
        "n": len(rows),
        "fusion_right": fusion_right,
        "buckets": buckets,
        "shares": shares,
        "accuracy": {
            "both": accuracy(y_true, [row["pred_both"] for row in rows]),
            "no_camera": accuracy(y_true, [row["pred_no_camera"] for row in rows]),
            "no_touch": accuracy(y_true, [row["pred_no_touch"] for row in rows]),
        },
        "macro_f1": {
            "both": macro_f1(y_true, [row["pred_both"] for row in rows]),
            "no_camera": macro_f1(y_true, [row["pred_no_camera"] for row in rows]),
            "no_touch": macro_f1(y_true, [row["pred_no_touch"] for row in rows]),
        },
    }


def summarise_by_condition(rows: list[dict[str, str]]) -> dict[str, dict]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row.get("condition") or "all"].append(row)
    return {condition: summarise(group) for condition, group in sorted(grouped.items())}


def occlusion_drops(score_fn, grid: int) -> list[list[float]]:
    """How much the chosen-class score falls when one cell of the image is hidden.

    ``score_fn(hidden)`` returns that probability. ``hidden`` is None for the
    full image, or ``(row, col)`` for the cell to blank. ``grid`` is the number
    of cells along each side. The returned value at ``[row][col]`` is
    baseline minus the occluded score, so a large positive drop means the model
    was using that cell.

    Use this on one branch at a time (camera image, or touch image) after the
    which-input table has shown that the branch matters. Hiding a cell is a
    different question from hiding a whole sense.
    """
    if grid < 1:
        raise ValueError("grid must be at least 1")
    baseline = score_fn(None)
    drops: list[list[float]] = []
    for row in range(grid):
        drops.append(
            [baseline - score_fn((row, col)) for col in range(grid)]
        )
    return drops


def render_report(source: Path, by_condition: dict[str, dict]) -> str:
    lines = [
        "# Which sense the model uses",
        "",
        f"Source: `{source}`",
        "",
        "Counted from the prediction file. Blanking one input must match the blank role 3 used for modality dropout.",
        "",
    ]
    for condition, summary in by_condition.items():
        lines.append(f"## Condition: {condition}")
        lines.append("")
        lines.append(f"Examples: {summary['n']}. Fusion correct: {summary['fusion_right']}.")
        lines.append("")
        lines.append("| Input | Accuracy | Macro F1 |")
        lines.append("| --- | ---: | ---: |")
        for key, label in (
            ("both", "Camera and touch"),
            ("no_camera", "Camera removed"),
            ("no_touch", "Touch removed"),
        ):
            lines.append(
                f"| {label} | {summary['accuracy'][key]:.4f} | {summary['macro_f1'][key]:.4f} |"
            )
        lines.append("")
        lines.append("Shares are among examples the fused prediction gets right.")
        lines.append("")
        lines.append("| Bucket | Count | Share of fusion-correct |")
        lines.append("| --- | ---: | ---: |")
        for name in RELIANCE_BUCKETS:
            lines.append(
                f"| {name} | {summary['buckets'][name]} | {summary['shares'][name]:.4f} |"
            )
        lines.append("")
        lines.append(
            f"Fusion wrong: {summary['buckets']['fusion_wrong']} "
            "(left out of the shares above)."
        )
        lines.append("")
    lines.extend(
        [
            "camera_necessary: still right with touch removed, wrong with the camera removed.",
            "",
            "touch_necessary: still right with the camera removed, wrong with touch removed.",
            "",
            "either_sufficient: right from either input alone.",
            "",
            "both_required: right only when both inputs are present.",
            "",
        ]
    )
    return "\n".join(lines)


def write_report(predictions: Path, out: Path) -> str:
    by_condition = summarise_by_condition(load_predictions(predictions))
    text = render_report(predictions, by_condition)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return text


def predictions_from_model(model, examples, device: str = "cpu"):
    """Run both / no-camera / no-touch forward passes.

    Each example is a dict with ``example_id``, ``y_true``, ``camera`` and
    ``touch``. The tensors are already normalised as in training, shaped
    ``[3, H, W]`` or ``[1, 3, H, W]``, with H = W = IMAGE_SIZE unless role 2
    changed it. ``model(camera, touch)`` returns logits.

    The blank input is ``torch.zeros_like`` on that normalised tensor. Use this
    only if role 3's modality dropout zeros the tensor the network receives.
    If dropout zeros the image before normalisation, pass already-blanked
    tensors in a CSV instead of calling this function.
    """
    import torch

    model.eval()
    rows = []
    with torch.no_grad():
        for example in examples:
            camera = _batch(example["camera"], device)
            touch = _batch(example["touch"], device)
            rows.append(
                {
                    "example_id": str(example["example_id"]),
                    "y_true": str(example["y_true"]),
                    "pred_both": _predict_label(model, camera, touch, example),
                    "pred_no_camera": _predict_label(
                        model, torch.zeros_like(camera), touch, example
                    ),
                    "pred_no_touch": _predict_label(
                        model, camera, torch.zeros_like(touch), example
                    ),
                }
            )
    return rows


def _batch(tensor, device: str):
    batched = tensor.to(device)
    if batched.dim() == 3:
        batched = batched.unsqueeze(0)
    if batched.dim() != 4:
        raise ValueError("camera and touch tensors must be [3, H, W] or [1, 3, H, W]")
    return batched


def _predict_label(model, camera, touch, example) -> str:
    import torch

    logits = model(camera, touch)
    if not torch.is_tensor(logits):
        logits = torch.as_tensor(logits)
    index = int(logits.reshape(-1, logits.shape[-1]).argmax(dim=-1)[0])
    index_to_label = example.get("index_to_label")
    if index_to_label is None:
        return str(index)
    return str(index_to_label[index])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path, help="CSV exported by role 3 or 4")
    parser.add_argument(
        "-o",
        "--out",
        type=Path,
        default=Path("role6/which_sense_report.md"),
        help="Markdown summary to write",
    )
    args = parser.parse_args(argv)
    if not args.predictions.is_file():
        print(
            f"No prediction file at {args.predictions}. "
            "Role 3 or 4 exports example_id, y_true, pred_both, "
            "pred_no_camera, pred_no_touch once the fusion model has been run. "
            "This script does not invent those predictions.",
            file=sys.stderr,
        )
        return 2
    text = write_report(args.predictions, args.out)
    print(text)
    print(f"Wrote {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
