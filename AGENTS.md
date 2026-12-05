# Agents working in this repo

Read `README.md` and this file before changing anything. They are the contract. Do not rediscover the project from chat history.

## Who edits what

One person, one role folder. Do not rewrite another role's code unless that person asked you to.

Role 6 is Jad Merzouki (stakeholder, storyboard, which-sense analysis). Do not reassign roles 1–5. The charter names those people later. The owner invites Raphaël Dery, Pablo Pena Balet, Francisco Rato, Luis Henrich-Bandis, and Harshil Patel.

Suggested map:

- `role1-data/` — data lead. One CSV the whole group uses.
- `role2-baselines/` — camera-only, touch-only, and the shared training script.
- `role3-fusion/` — two-branch fusion and modality dropout.
- `role4-robustness/` — darken, blur, occlusion, touch noise.
- `role5-evaluation/` — metrics, confusion matrices, demo clip.
- `role6/` — stakeholder, storyboard, which-sense analysis. Already started.

## Scientific rules

Never invent accuracy, F1, confusion-matrix counts, or dataset counts. If a checkpoint or CSV is missing, say so and stop. Do not create a results file of fake numbers. The unit tests in `role6/` use made-up rows to check the counting rule; those rows are not project results and must not be copied into a report.

The modality-dropout blank is zeros after ImageNet normalisation: the tensor the network receives, filled with zeros. Use that same tensor at train time and at test time. A black image before normalisation is a different input, because normalisation then shifts the zeros. Role 3 documents the blank in `role3-fusion/` when that code exists. Until then, follow this choice. `predictions_from_model` in `role6/which_sense.py` blanks with `torch.zeros_like` on an already normalised `[3, 224, 224]` tensor.

`which_sense.py` is the reliance analysis. Do not change its bucket definitions (`camera_necessary`, `touch_necessary`, `either_sufficient`, `both_required`, `fusion_wrong`) without asking role 6.

Image size default is 224 until roles 2 and 3 confirm it. The seed belongs to roles 2 and 3. Do not invent one. When they choose it, record it in `README.md`.

## Data and what stays out of git

Touch and Go (Yang et al., NeurIPS 2022) is CC BY. Do not commit the raw images. Role 1's manifest stores paths; the image files stay local.

Part A code, Part A models, and the Part A dataset stay out of this repo.

This GitHub repo is public. Do not commit `Part_B_Topic_Proposal.pdf`, `Part_B_Direction_D_Reading_Brief.pdf`, or the DL final-project briefing PDF. They are lecturer material, and the reading brief contains figures taken from papers. `.gitignore` already excludes them, plus `.DS_Store`, `__pycache__`, `.venv`, checkpoints (`*.pt`, `*.pth`, `*.ckpt`), and dataset directories.

Do not commit secrets (`.env`, credentials, tokens).

## What each role hands on

Role 1 writes `role1-data/manifest.csv` with columns `camera_path`, `touch_path`, `material`, `video_id`, `split`. Split by `video_id`. Every other role reads that file.

Role 2 trains camera-only and touch-only ImageNet ResNet-18 models and owns the shared training script. Role 3 calls that script. All four models use the same training settings.

Role 3 trains fusion and fusion with modality dropout. The forward call role 6 hooks is `model(camera, touch)` → logits. When a sense is removed, pass the agreed blank, not a new kind of image.

Role 4 applies darken, blur, occlusion, and touch noise. Export predictions with columns `example_id`, `y_true`, `pred_both`, `pred_no_camera`, `pred_no_touch`, and optional `condition` (`clean`, `dark`, `blur`, `occlusion`, `touch_missing`, or the level names role 4 actually uses). Material names must match `y_true` exactly.

Role 5 computes accuracy and macro F1, draws confusion matrices, and cuts the demo clip from those tables. Macro F1 is the unweighted mean of per-class F1 for classes that appear in `y_true`.

Role 6 counts which sense the fusion model used. From `role6/`:

```bash
python3 -m unittest test_which_sense.py
```

A predictions file is counted with:

```bash
python role6/which_sense.py path/to/predictions.csv -o role6/which_sense_report.md
```

If the predictions file is not there, the script stops and writes nothing. Do not fill the report by hand.

## Submission

Video under 5:00. Code zip with `TRAIN=False`, loading saved weights. No raw data in the zip. Numbers spoken in the video match the notebook. The coordinator uploads once, not every member.

## Papers to cite

- Zhang et al., IEEE T-RO 2025, arXiv:2501.02303. Vision-plus-touch fusion in clean lab conditions on objects seen in training.
- Khurana, Wei and Zhang, ICRA 2026, arXiv:2512.01908. Same limit: clean lab, objects seen in training.
- Yang et al., Touch and Go, NeurIPS 2022. The dataset. Licence CC BY.

The project question is whether a fused ResNet-18 still recognises material when one sense fails, on objects held out by video, after training with modality dropout.

## Stakeholder wording

`role6/stakeholder_research.md` is the source for the pitch. `role6/storyboard.md` is the source for what is said on camera. Do not invent a third version.

Two failures, used in the same words everywhere:

- The camera cannot see: crushed, dirty, overlapping, or the gripper in frame. Tests: darken, blur, occlusion.
- The camera sees and still cannot tell: visible light, a lookalike polymer. Touch helps when the two materials do not feel the same. A pair that looks alike and feels alike is the limit, and the confusion matrix is where that is said.

Camera-only is the plant today. Touch is the backup. If the fingertip never makes contact, the camera answer remains. That is modality dropout, not a second model.

Recycleye’s 15% to 3% contamination, their picks per minute, AMP’s up to 80 a minute and up to 99%, the Virginia +10%, and AMP’s estimate of more than USD 200 billion unrecovered are reports about their cameras. Zhang et al.’s about $50 is their estimate for one ViTacTip. None of these are scores from this repo. Do not write them into a results table, a chart title, or a notebook output.
