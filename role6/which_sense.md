# Which sense the model relies on

Role 6’s technical piece. The project folder has no fusion checkpoint and no stress-test output yet, so this is the analysis itself: the counting rule, the file roles 3 and 4 export, and a spatial check for later. It does not contain results.

## What gets compared

For every test example the fusion model is run three times:

- **Both.** Camera image and touch image, as stored.
- **Camera removed.** Camera branch replaced by the same blank role 3 uses for modality dropout. Touch image unchanged. Column: `pred_no_camera`.
- **Touch removed.** Touch branch blank, camera image unchanged. Column: `pred_no_touch`.

The blank has to be the one used in training. If dropout zeros the tensor after ImageNet normalisation, zeros of that tensor are the right blank. If dropout zeros the picture before normalisation, the blank is a black image passed through the same normalisation. Mixing those two makes the “removed” input a third kind of picture, and the reliance counts are then wrong.

Image size follows roles 2 and 3. The ResNet-18 default in `which_sense.py` is 224. The seed is theirs too. This script does not retrain and does not set a seed; it only reads predictions.

Role 1’s shared table stays the source of the rows: camera path, touch path, material, video id, split. Run this on the test split only.

## How to read a row

The four buckets below are counted only when `pred_both` is the true material.

| Bucket | Camera removed | Touch removed | What to say |
| --- | --- | --- | --- |
| `camera_necessary` | wrong | right | The camera input is what kept the prediction right. |
| `touch_necessary` | right | wrong | The touch input is what kept the prediction right. |
| `either_sufficient` | right | right | Either sense was enough. |
| `both_required` | wrong | wrong | Neither sense was enough on its own. |

`fusion_wrong` is every example the fused prediction misses. Those rows stay out of the shares, and they are counted underneath. Accuracy and macro F1 are reported for all three input settings, over every row in the condition, including the ones fusion gets wrong.

Macro F1 is the unweighted mean of per-class F1 for classes that appear in `y_true`.

An optional `condition` column (`clean`, `dark`, `blur`, `occlusion`, `touch_missing`, or the level names role 4 actually uses) makes one block per stress-test setting. That is how this table sits next to role 4’s chart: the chart is accuracy as the camera gets worse; this table says whether the remaining accuracy is coming from touch.

## What a bucket means on the belt

The counts follow the rules above. The words in the video follow `stakeholder_research.md`. Company purity figures, picks per minute, and the USD 200 billion estimate are not outputs of this script.

| Bucket, on a fusion-correct example | Plant sentence |
| --- | --- |
| `touch_necessary` | The camera could not see, or the picture was a poor match, and touch kept the material. Crushed, dirty, overlapping, gripper in frame, or a lookalike that does not feel the same. |
| `camera_necessary` | Touch was not what saved it. The fingertip missed, and the camera answer remained. |
| `either_sufficient` | Either sense was enough. The model is not depending on one branch. |
| `both_required` | Neither sense was enough alone. |
| `fusion_wrong` | The fused answer was already wrong. If the confused materials look alike and feel alike, that is the bioplastic limit: touch may not save it. Say so. Do not describe that row as a success of the gripper check. |

`dark`, `blur`, and `occlusion` are the “camera cannot see” conditions. `touch_missing` is the missed grasp. A rise in `touch_necessary` as the camera gets worse is the result the stakeholder section is waiting on. A rise in `camera_necessary` under those same conditions means the model is still ignoring touch.

## Export

UTF-8 CSV, one row per test example per condition:

```
example_id,y_true,pred_both,pred_no_camera,pred_no_touch,condition
```

`condition` may be omitted. Material names must be spelled the same way in `y_true` and the three prediction columns.

```
python role6/which_sense.py path/to/predictions.csv -o role6/which_sense_report.md
```

If the file is not there, the script stops and writes nothing. The video uses the report only after it has been regenerated from the notebook’s test predictions, and the accuracy line for “camera and touch” has to match the fusion number roles 3 and 4 already reported.

`predictions_from_model` in `which_sense.py` is the hook for role 3’s network: `model(camera, touch)` returns logits, tensors are `[3, 224, 224]` or a batch of one, already normalised. It blanks with `torch.zeros_like`. PyTorch is not required to count a CSV.

## Heatmaps, after the table

Hiding a whole sense answers which input the decision used. Hiding one cell of one image answers where in that image. Do the cell check only on a branch the table says is necessary, on a few test examples role 5 is already showing as failures.

`occlusion_drops(score_fn, grid)` divides one image into a `grid` by `grid` set of cells. `score_fn(None)` is the probability of the predicted class on the full image. `score_fn((row, col))` is that probability with one cell blank. The returned value is how far the probability fell. A large drop means that cell was carrying the decision. It is a check of a handful of frames for the demo, not a second test metric.

The counting rules are checked with made-up rows, not project results:

```
python3 -m unittest test_which_sense.py
```

Run that from `role6/`.
