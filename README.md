# Seeing and Feeling

Direction D: visuo-tactile material recognition that still works when one sense fails. The stakeholder is robotic waste sorting (Recycleye, AMP Robotics). The proof of concept is a documented subset of Touch and Go (Yang et al., NeurIPS 2022, CC BY), not a plant deployment.

The pitch is written in `role6/stakeholder_research.md`, and the video follows `role6/storyboard.md`. Two plant failures: the camera cannot see (crushed, dirty, overlapping, gripper in frame), or it sees and still cannot tell (visible light, a lookalike polymer). Touch is the backup when the picture is bad. The camera answer remains when the fingertip never makes contact. Recycleye’s 15% to 3% contamination, their picks per minute, AMP’s up to 80 a minute and up to 99%, the Virginia +10%, and AMP’s estimate of more than USD 200 billion unrecovered are their reports about their cameras. They are not metrics from this repo. Zhang et al.’s about $50 is their estimate for one ViTacTip, not a sorting cell and not the GelSight in Touch and Go.

## Team

- Jad Merzouki — role 6, stakeholder and video
- Raphaël Dery — role to assign
- Pablo Pena Balet — role to assign
- Francisco Rato — role to assign
- Luis Henrich-Bandis — role to assign
- Harshil Patel — role to assign

The owner invites Raphaël Dery, Pablo Pena Balet, Francisco Rato, Luis Henrich-Bandis, and Harshil Patel. Roles 1–5 stay unassigned until the charter names them. Do not reassign role 6.

## Role folders

| Folder | Owns | Person |
| --- | --- | --- |
| `role1-data/` | Shared manifest, split by video | to assign |
| `role2-baselines/` | Camera-only, touch-only, shared training script | to assign |
| `role3-fusion/` | Two-branch fusion and modality dropout | to assign |
| `role4-robustness/` | Darken, blur, occlusion, touch noise | to assign |
| `role5-evaluation/` | Metrics, confusion matrices, demo clip | to assign |
| `role6/` | Stakeholder, storyboard, which-sense analysis | Jad Merzouki |

Read `AGENTS.md` before editing. One person, one role folder.

## Shared contract

Role 1 produces one CSV, `role1-data/manifest.csv`, with columns `camera_path`, `touch_path`, `material`, `video_id`, `split`. Split by video so frames from the same video do not land in two splits. Everyone trains and evaluates from that file.

Image size default is 224 (ImageNet ResNet-18) until roles 2 and 3 confirm it.

The seed is set by roles 2 and 3. It is not chosen yet. Record it in this section once it is known.

## Models

Four models, all ImageNet ResNet-18, same training settings:

- camera-only
- touch-only
- fusion
- fusion with modality dropout

The modality-dropout blank is zeros of the tensor the network receives, after ImageNet normalisation. Role 3 uses that same blank at train and test, and writes the choice in `role3-fusion/` when the code exists. `role6/which_sense.py` blanks with `torch.zeros_like` on that tensor.

## Submission

Video under 5:00. Code zip with `TRAIN=False`, loading saved weights. No raw data in the zip. Numbers in the video match the notebook. The coordinator uploads, not every member.

## Role 6 check

From `role6/`:

```bash
python3 -m unittest test_which_sense.py
```

Predictions CSV columns: `example_id`, `y_true`, `pred_both`, `pred_no_camera`, `pred_no_touch`, and optional `condition`. The blank input must match role 3's modality-dropout blank.

This repository does not contain accuracy, F1, or dataset counts. Do not add a results file of made-up numbers.

## Course files kept local

This repository is public. These lecturer PDFs stay on disk and are not in git. They are course material, and the reading brief contains figures taken from papers:

- `Part_B_Topic_Proposal.pdf`
- `Part_B_Direction_D_Reading_Brief.pdf`
- `DL_Final_Project_Briefing_Key_Information_2026-11-10 15.18.52.pdf`

## Data

Touch and Go is CC BY (Yang et al., NeurIPS 2022). Do not commit the raw images. Part A code, models, and the Part A dataset stay out of this repo.

## References

- Zhang et al., IEEE T-RO 2025, arXiv:2501.02303
- Khurana, Wei and Zhang, ICRA 2026, arXiv:2512.01908
- Yang et al., Touch and Go, NeurIPS 2022
