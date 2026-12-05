# First storyboard

About 4:45, inside the 4:30–4:50 target and under the 5:00 hard stop. Six speaking parts of about 45 seconds each. Role 6’s 45 seconds are split: 30 seconds to open, 15 seconds to close. Opening card 5 seconds. Closing card 10 seconds. This is a storyboard, not the final script. Each person writes their own words on 14–17 Dec, after the numbers exist. Anything in square brackets is filled from the notebook and must match it exactly.

Role 6 is Jad. Roles 1–5 stay as roles until the charter names them. Every speaker is named on screen for the whole of their segment, in their own voice. No AI voice, avatar, or text-to-speech.

Running order:

1. Opening card (0:00–0:05)
2. Role 6, problem and stakeholder (0:05–0:35)
3. Role 1, dataset (0:35–1:20)
4. Role 2, one sense is not enough (1:20–2:05)
5. Role 3, fusion and modality dropout (2:05–2:50)
6. Role 4, the key chart (2:50–3:35)
7. Role 5, demo and failure cases (3:35–4:20)
8. Role 6, funder close (4:20–4:35)
9. Closing card (4:35–4:45)

If a segment overruns, cut words, not the demo or the key chart. The edit stops at 4:50 even if a line is still unfinished.

## 1. Opening card — 0:00–0:05

Full frame, no speaker.

- Title: Seeing and Feeling
- Line under it: Material recognition that keeps working when one sense fails
- The six names, Role 6 listed as Jad Merzouki

## 2. Role 6 — problem and stakeholder — 0:05–0:35 (30 s)

On screen: Jad Merzouki, Stakeholder. Behind, a still of a belt with crushed, overlapping items (Recycleye fibre-line page, credited on the closing card), then a cut to the Southwark silicon gripper in frame, then a dark camera frame beside a GelSight frame.

Say, in substance, as two pains then the novelty. Wording follows `stakeholder_research.md`.

A camera names the material, then the arm picks. At Recycleye and at AMP, a wrong name is a wrong bale. The camera cannot see: the item is crushed, dirty and overlapping, or the gripper covers it. Or the camera sees and still cannot tell: visible light only, and a lookalike polymer can spoil the batch. Zhang and colleagues showed vision plus touch wins in a clean lab, on objects already seen. We test whether touch still helps when the camera fails, and when the object is new.

On-screen lower third, two lines:

- Cannot see: crushed, overlapping, gripper in frame
- Can see, still cannot tell: lookalike polymer

Then, for the last sentence: clean lab, known objects → damaged camera, unseen objects.

Leave the company percentages out of this opening. 15% to 3%, 55 picks a minute, 80 a minute, and the USD 200 billion estimate are their reports about their cameras. They are named in the close, with the source on screen, and they are not our scores.

## 3. Role 1 — dataset — 0:35–1:20 (45 s)

On screen: name, Data. A bar chart of touches per material, then a strip of frames from one video all marked train or all marked test.

Cover:

- Touch and Go (Yang et al., NeurIPS 2022, CC BY): a webcam image and a GelSight image for the same touch, 20 materials, we keep eight recycling ones.
- Count of touches in the subset, once the CSV exists: [N touches, N videos].
- The split is by video, so a test object is not in training. Say the train, validation and test counts.
- Point at one train frame and one test frame of the same material that are different objects.

Leave the licence and the citation to the closing card. Say “GelSight” once, so nobody thinks we filmed a ViTacTip.

## 4. Role 2 — why one sense is not enough — 1:20–2:05 (45 s)

On screen: name, Baselines. Two columns: camera-only and touch-only. Under each, test accuracy and macro F1 in the same size type.

Cover:

- Same ResNet-18, same image size, same seed, same epochs for every model. Role 2 owns that fairness point.
- Camera-only on a clean test image: [accuracy, macro F1].
- Touch-only on the same split: [accuracy, macro F1].
- Camera-only is the plant as it works today: Recycleye’s visible-light camera, AMP Neuron’s colour, shape and brand.
- One sentence on the papers’ pattern, and only if our clean-test numbers agree with it: vision carries the decision, touch is the weaker backup. SARL’s material column, in their clean lab images, is touch-only 52.00%, vision-only 96.76%, fused 99.27%. If our numbers disagree, say what we measured. Never put those three paper figures under our test-set heading.

## 5. Role 3 — how the senses are combined — 2:05–2:50 (45 s)

On screen: name, Fusion. The method diagram, full frame for at least 15 seconds.

Diagram, left to right:

- Camera image → ResNet-18 branch
- Touch image → ResNet-18 branch
- The two feature vectors joined
- Classifier → material
- A second copy of the same diagram with one input greyed, labelled “modality dropout: one input hidden at random during training”

Cover:

- Fusion trained without dropout: [accuracy, macro F1] on the clean test set.
- Fusion trained with modality dropout: [accuracy, macro F1] on the same clean test set.
- One sentence: dropout is the fallback. Camera blocked, touch still answers. Fingertip misses, the camera answer remains. A model that collapses when one branch is hidden has not learned that. The proof is role 4’s chart, not the clean-set number.

## 6. Role 4 — when a sense fails — 2:50–3:35 (45 s)

On screen: name, Robustness. The key chart for most of the segment. Accuracy on the vertical axis, camera degradation on the horizontal, one line per model: camera-only, touch-only, fusion, fusion with dropout. Touch-only is flat, because we did not degrade the camera for that line; say so, or the flat line looks like a bug.

Name the lines as the plant pains, then read the values. Blur and occlusion are “the camera cannot see” (crushed, dirty, overlapping; the Southwark gripper in frame). A missing touch image is the other branch: the fingertip never made contact, so the camera answer has to remain.

Cover, pointing at the lines:

- As the camera goes from clean to dark (and, if time, blur and occlusion), camera-only falls from [a%] to [b%].
- Fusion with dropout falls from [c%] to [d%].
- The gap at the worst camera setting is [d − b] points.
- One unseen-object sentence: these points are the video-held-out test set, not a reshuffle of training objects.
- If touch noise or a missing touch image was run, one clause: with the camera clean and the touch removed, dropout fusion lands at [e%], next to the camera-only line.

The sentence this chart is allowed to support: fusion with dropout falls more slowly than the camera-only line, on objects held out by video. It does not support a plant payback, a purity percentage, or a picks-per-minute claim.

Read the numbers off the chart. Do not round them differently from the axis labels.

## 7. Role 5 — demo and what it gets wrong — 3:35–4:20 (45 s)

On screen: name, Evaluation. The demo clip, then one confusion matrix or two failure stills.

Demo, about 20 seconds: one test touch, played as the Southwark pick. The gripper covers the camera, or the frame darkens. Three predictions update, green if correct, red if wrong. Prefer a clip where camera-only goes red and dropout fusion stays green, which is touch keeping the material the camera lost. If no such test example exists, show the true failure and say so.

Then two failure cases, named:

- A pair of materials the matrix confuses: [material A] read as [material B], [count] times. Say whether they look alike, feel alike, or both. The limit from the stakeholder note: a pair that looks alike and feels alike, the bioplastic case, is the one touch may not save. If that is the pair on screen, say so.
- A case where removing one sense flips a correct fusion answer. That case comes from role 6’s table; role 5 points at the still. Touch-necessary is the blocked camera. Camera-necessary is the missed grasp.

State accuracy and macro F1 for the model the demo uses, the same figures as role 3 or 4, whichever model is on screen.

## 8. Role 6 — funder close — 4:20–4:35 (15 s)

On screen: Jad Merzouki, Stakeholder. Two sourced lines, stacked:

- Recycleye fibre line, their report: contamination 15% to 3%. Their camera robot, not our model.
- ViTacTip, authors’ estimate about $50 (Zhang et al., T-RO 2025). Force sensors in that paper $3,000–$5,000.

Say, in substance:

Recycleye’s own vision robot is what they report taking that fibre line from 15% contamination to 3%. A wrong material is what the bale is worth, at their plant and at AMP, where a buyer can reject the load. The fingertip in the reading-list paper is estimated at about $50. The network you just saw uses touch when the camera cannot see, and keeps the camera answer when the fingertip never lands.

If the 15 seconds overrun, cut the $50 line before the attribution. The attribution is the line that stops a marker treating their purity figure as ours.

Do not say we installed that sensor. Do not say $50 is the cost of the GelSight in Touch and Go. Do not put AMP’s 80 picks a minute, 99% accuracy, Virginia +10%, or the USD 200 billion estimate in this sentence unless the source is on screen and the words “their report” are spoken. The close as written leaves those AMP figures out.

## 9. Closing card — 4:35–4:45 (10 s)

Full frame.

Who did what (fill the five names from the charter):

- Data: role 1, [name]
- Baselines: role 2, [name]
- Fusion: role 3, [name]
- Robustness: role 4, [name]
- Evaluation and demo: role 5, [name]
- Stakeholder, script, edit: Jad Merzouki

Credits, small but readable:

- Zhang, Fan, Lin, Li, Cong, Liu, Lepora, Luo, IEEE T-RO 2025, arXiv:2501.02303
- Khurana, Wei, Zhang, ICRA 2026, arXiv:2512.01908
- Yang et al., Touch and Go, NeurIPS 2022, CC BY
- Recycleye fibre-line page, for the belt still and the 15% to 3% line
- Recycleye Southwark page, for the silicon gripper
- TechFinitive interview, for the lookalike-polymer line in the opening
- Circular Online, only if the “camera sees only what it is pointed at” line is spoken
- Ellen MacArthur Foundation, AMP Robotics case, only if an AMP still or figure is on screen

## Edit rules to check before anyone records

- File: `GroupXX_TactileDL_Video.mp4` and `GroupXX_TactileDL_Video.srt`. 1920×1080, under 1 GB, under 5:00.
- Subtitles follow the spoken words, including every number.
- Every number on screen is the number in the notebook. Role 6 does not invent a figure to make a sentence land.
- Opening card about 5 seconds, closing card about 10 seconds, names on the closing card.
- Role 5 runs the final review. The coordinator uploads once everyone has signed off. Role 6 edits; role 6 does not upload.
- Final script date in the team plan: 14–17 Dec. Record and edit: 18–20 Dec.

## What each role owes the edit

| Role | Picture the edit needs | Words |
| --- | --- | --- |
| 1 | Counts-per-material chart; one train video and one test video of the same material | Dataset segment |
| 2 | Clean-test accuracy and macro F1 for camera-only and touch-only | Baselines segment |
| 3 | Method diagram; clean-test numbers for both fusion models | Fusion segment |
| 4 | Accuracy-versus-degradation chart, one line per model | Robustness segment |
| 5 | Demo clip; confusion matrix; two failure stills | Demo segment |
| 6 | Belt still and Southwark gripper still, each credited; on-screen label that 15% to 3% is Recycleye’s camera robot; $50 line with the paper citation; which-sense counts once `role6/which_sense.py` has a real predictions file | Opening (two pains) and close |
