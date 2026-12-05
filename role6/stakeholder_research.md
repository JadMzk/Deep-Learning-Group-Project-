# Stakeholder research: robotic waste sorting

Role 6 note for the group video. Audience for the video: a robotics engineer, a plant operator, and a funder. Figures below are quoted from the named sources. Company case studies are company-reported.

**Novelty, one sentence (opening):** Zhang et al. (IEEE T-RO 2025) and Khurana, Wei and Zhang (ICRA 2026) test vision-plus-touch fusion in clean lab conditions on objects seen in training; we test whether a fused ResNet-18 still recognises material when one sense fails, on objects held out by video, after training with modality dropout.

## Named stakeholder

The stakeholder is a materials recovery facility that sorts recyclables with a camera and a robot arm. Two public examples:

- **Recycleye (London).** Sells a camera box plus a robot that picks off a belt. At Veolia’s Southwark Integrated Waste Management Facility the robot pulls paper, card, mixed plastics and beverage cartons off the aluminium line so the remaining stream is aluminium. The pick is a silicon gripper and a pulse of compressed air, 35 to 50 items a minute. The camera is visible-light only. Recycleye’s own description of the job is that each object is usually crushed, dirty and overlapping.
- **AMP Robotics.** AMP Neuron uses cameras to tell paper, plastics and metals apart by colour, size, shape and brand. AMP Cortex does the pick. The Ellen MacArthur Foundation’s write-up of the company reports up to 80 items a minute and accuracy up to 99%, and quotes AMP’s estimate that more than USD 200 billion of recyclables go unrecovered each year. AMP also points to tighter rules on how much contamination a bale may contain before a buyer rejects it.

## Pain points, and how the model helps

Read this as a plant walkthrough. The numbers are the companies’ own reports, or the papers’. They measure today’s camera robots and today’s lab sensors. They are not scores from our model. The proof of concept is a classifier on Touch and Go, a webcam frame paired with a GelSight frame. It is not installed on a Recycleye or AMP line.

```mermaid
flowchart TB
  model["Our model: camera plus touch, and an answer when one sense fails"]
  model --> rPain["Recycleye pain: visible light, crushed and overlapping items, a lookalike polymer spoils the batch"]
  rPain --> rHelp["Help: touch on the gripper when the camera is blocked or the picture is a poor match"]
  model --> aPain["AMP pain: the class comes from colour, shape and brand, then the arm picks before a person can undo it"]
  aPain --> aHelp["Help: touch is a second vote, and the camera answer remains if the fingertip never makes contact"]
```

### What goes wrong in the fraction of a second before the pick

A camera looks down at a belt and names the material. The arm picks. A wrong name puts the item in the wrong bale. The operator then re-sorts by hand, or the reprocessor sends the bale back. Both of our stakeholders already live on that camera-then-pick loop. The pain is the name, not the arm.

There are two different failures, and they need different sentences in the video.

**The camera cannot see.** Recycleye’s fibre-line page says each object is usually crushed, dirty and overlapping. On a wide belt a carton is confused with paper (Paloma Aldeguer, Recycleye). Circular Online’s interview with their technical sales manager adds the geometric limit: the camera sees only what it is pointed at, and the robot picks only what it can reach, so the belt works when waste sits in a single layer. A gripper on the item, a label, or a neighbour is the same kind of hole in the picture. At Veolia Southwark the pick is a silicon gripper and a pulse of air, 35 to 50 items a minute, pulling paper, card, mixed plastics and beverage cartons off the aluminium line. The gripper is in the camera’s scene on every one of those picks.

**The camera sees, and still cannot tell.** Recycleye’s cameras use the visible spectrum. Their interview on TechFinitive uses bioplastics as the hard case: they look exactly like the polymer they replace, “AI works like the human eye,” and a wrong polymer in the bale can ruin the batch because the material is no longer structurally stable. The same plant logic shows up on the FCC Environment HDPE line in Reading, where coloured detergent bottles must stay out of food-grade natural HDPE. Recycleye report 55 picks a minute, 99% purity and under 1% contamination on that line. On a European fibre line they report contamination falling from 15% to 3%, purity up 12 points, payback stated as 1.7 years, with metals, film and mixed plastics pulled out, and a weaker result on metals. Those figures are Recycleye describing their current vision robot. Quote them as the size of the purity problem. Do not say our network produced them.

AMP’s version of the same loop is AMP Neuron and AMP Cortex. Neuron names paper, plastics and metals from colour, size, shape and brand. Cortex picks. The Ellen MacArthur Foundation’s account reports up to 80 items a minute and accuracy up to 99%. At that rate a wrong class is in the bale before anyone pulls it back. The same account quotes AMP’s estimate that more than USD 200 billion of recyclables go unrecovered each year, and it ties the business to stricter limits on how much contamination a buyer will accept. One Virginia site recovered 10% more material after AMP’s own system. Again, that is their camera robot, reported by the foundation. It tells the funder why a wrong or missed material costs money. It is not an effect we measured.

### Where our model meets each pain

The plant today is the camera-only ResNet-18. Ours adds a touch image from the contact, and it is trained so that hiding one input does not make the answer collapse.

| Pain, with the evidence | What the plant feels | What we change |
| --- | --- | --- |
| Crushed, dirty, overlapping items; carton read as paper (Recycleye fibre line) | The picture is blurred or partly hidden, so the class flips | Blur and occlusion on the camera image. Touch is unchanged, so fusion can keep the material the camera lost |
| Gripper in the frame on every pick (Southwark: silicon gripper, 35–50 picks a minute) | Part of the object is covered at the moment that matters | The same occlusion test. This is the frame the demo should darken or cover while the prediction stays green |
| Visible light only; a lookalike spoils the batch (TechFinitive; HDPE line separating detergent bottles from food-grade HDPE) | Two materials share a colour and a shape | Touch helps when they do not share a feel: glass against plastic, paper against fabric, metal against a soft polymer. The confusion matrix is the check. A bioplastic that looks and feels like the polymer it imitates is the case touch may not save. Say that limit out loud |
| Neuron’s class is colour, shape and brand, then Cortex picks at up to 80 a minute (Ellen MacArthur Foundation on AMP) | A bad visual cue is committed at line speed | Touch is a second vote before the pick. If the fingertip misses the object, modality dropout is what keeps the camera answer instead of a guess |
| Buyers reject a dirty bale; AMP’s unrecovered-material estimate is over USD 200 billion a year | Purity is the price | The funder chart is accuracy against camera quality, one line per model. The claim is a slower fall for fusion with dropout, on objects held out by video. The claim is not a plant payback |

SARL is the reason to expect touch to be the backup rather than the main sense. On their material column the reading brief records touch-only 52.00%, vision-only 96.76%, fused 99.27% top-1, in clean lab images of known conditions. Vision carries the decision there. Our question is whether the small touch gain is still there after the camera image is damaged, and on an object the training videos never contained. Zhang et al. and SARL do not run that test.

The hardware sentence stays narrow. Zhang et al. estimate about $50 for one ViTacTip, printing plus camera, against $3,000–$5,000 for an ATI Axia80-M20 or NBIT force sensor. That is an authors’ estimate for a fingertip, not a price for a sorting cell and not the cost of the GelSight in Touch and Go. The product we can actually put on their gripper computer is the network: a small ResNet-18 that checks the camera when the picture is bad.

The group’s material subset (plastic, metal, glass, paper, synthetic fabric, natural fabric, wood, rubber) is chosen so it lines up with streams these plants already talk about: paper and card, plastics, metals, and contaminants that feel different from the target. The public Recycleye installs checked for this note are fibre, HDPE and aluminium lines. Glass and textiles are in our subset because they are standard recovery streams and they are classes in Touch and Go; this note does not claim a named Recycleye glass or textile installation.

The proof of concept is a classifier on Touch and Go (a webcam image paired with a GelSight touch image), not a trial on a Recycleye or AMP line. The video should say that in one line so the funder hears a lab result, not a plant deployment.

## Where the camera fails, and what we actually test

Recycleye’s fibre-line write-up says the camera has to identify objects that are crushed, dirty and overlapping, on a wide belt where a carton can look like paper. Their interview on visible-light vision makes the same point for lookalike plastics: if two materials look the same, a camera trained like the human eye cannot separate them, and a wrong polymer in a bale can spoil the batch.

That plant language maps onto the four degradations in the topic proposal. Role 4’s stress tests are the evidence; this note only fixes the wording so the chart and the pitch use the same names.

| What the plant sees | What we do to the image | Which model should survive it |
| --- | --- | --- |
| Darkness, a covered belt, a failed lamp | Darken the camera image | Fusion, and touch-only |
| Dirt, motion, a soft focus | Blur the camera image | Fusion, and touch-only |
| The gripper, a label, or another item in the way | Cover part of the camera image | Fusion, and touch-only |
| A missed grasp, or no contact reading | Noise on the touch image, or the touch image removed | Fusion, and camera-only |

A camera-only model is the plant as it works today. The result we want on the key chart is a fusion model whose accuracy falls slowly as the camera gets worse, because training hid one input at random (modality dropout) and the network learned to use the other.

## Three audiences

**Robotics engineer.** The network is an ImageNet ResNet-18, one branch for the camera and one for the touch image, joined before the classifier. That is a standard, small model, the kind a gripper computer can run. The behaviour we owe the engineer is a graceful fallback: when the camera input is removed, the prediction should move toward the touch-only answer, and when the touch input is removed it should move toward the camera-only answer. A sudden collapse to chance, which is what a fusion model does if it secretly uses only one branch, is the failure this role’s analysis is there to catch.

**Plant operator.** The operator’s loss is manual re-sorting and a bale the reprocessor sends back. Recycleye’s fibre-line case study, which is their own report, says contamination went from 15% to 3% (97% purity), purity up 12 points, with a stated payback of 1.7 years. Contaminants pulled were metals, film and mixed plastics; they also say the robot was less successful on metals. On the FCC Environment HDPE line in Reading they report 55 picks a minute, 99% purity and under 1% contamination. Those numbers are the “fewer items in the wrong bin” claim, attributed to Recycleye, not measured by us. Our demo is the matching picture: the camera frame going dark, the fusion prediction staying on the right material, shown in green, while the camera-only prediction goes wrong, shown in red.

**Funder.** Cleaner material sells and contaminated material does not. AMP, via the Ellen MacArthur Foundation, ties purity to the resale value of the bale and to import rules that reject contaminated loads. The hardware line in the pitch has to stay inside what Zhang et al. wrote. In the force-sensing section of the ViTacTip paper they say standard force sensors such as the ATI Axia80-M20 and the NBIT cost between $3,000 and $5,000, and then: “The estimated cost for each ViTacTip sensor is about $50, including the costs for 3D printing and camera.” That $50 is the authors’ estimate for one sensor (printing plus camera). It is not a quote for a sorting cell, a robot arm, or a GelSight. Our dataset is GelSight images from Touch and Go. The honest funder sentence is: the reading-list fingertip sensor is estimated at about $50, against a few thousand dollars for a commercial force sensor, and the model we trained is the software that would sit on a gripper and check the camera when the picture is bad.

## What the two papers already show, and what we add

Both papers are from Dr Dandan Zhang’s lab. SARL is co-first-authored by Lan Wei. The markers know the numbers, so the video should quote them and then say what we did not copy.

ViTacTip (Zhang et al., IEEE T-RO 2025) builds one fingertip camera that sees the object through a clear skin and sees the skin deform. On their lab benchmarks, the fused sensor beats a touch-only TacTip and a vision-only ViTac. The splits are inside the same objects and fabrics, so a high accuracy there is recognition of items the model has already seen. Their GAN results are scored as image similarity. They do not report a material classifier under darkness, blur, occlusion, or a missing touch image.

SARL (Khurana, Wei and Zhang, ICRA 2026) learns from unlabelled ViTacTip images. On the material column of their modality ablation the reading brief records touch-only (TacTip) 52.00%, vision-only (ViTac) 96.76%, fused (ViTacTip) 99.27% top-1. Vision carries the decision; touch adds a smaller, consistent gain. Same limitation: clean captures, known conditions.

We add three things, and only these:

1. A documented subset of Touch and Go (Yang et al., NeurIPS 2022, CC BY): paired webcam and GelSight frames, about eight recycling materials, split by video so the test objects are unseen.
2. The same ResNet-18 trained four ways: camera only, touch only, fusion, and fusion with modality dropout.
3. A stress test at several levels of darkening, blur, occlusion and touch noise, plus this role’s check of which input the fusion model actually uses.

## Back-up stakeholders

Use these only if the material subset changes. Do not put them in the video while recycling stays the stakeholder.

- Warehouse picking (Ocado): indoor packaged goods, where the gripper or a neighbouring item blocks the camera.
- Legged inspection (ANYbotics, Boston Dynamics): outdoor terrain, where mud, glare or darkness takes the camera out.

## Sources

- D. Zhang, W. Fan, J. Lin, H. Li, Q. Cong, W. Liu, N. F. Lepora, S. Luo, “Design and Benchmarking of A Multi-Modality Sensor for Robotic Manipulation with GAN-Based Cross-Modality Interpretation,” IEEE Transactions on Robotics, vol. 41, pp. 1278–1295, 2025. arXiv:2501.02303. The $50 estimate and the $3,000–$5,000 force-sensor prices are in the force-sensing results (Section IV-C of the arXiv HTML).
- G. Khurana, L. Wei, D. Zhang, “Spatially-Aware Self-Supervised Representation Learning for Visuo-Tactile Perception” (SARL), ICRA 2026. arXiv:2512.01908. Modality-ablation figures are as extracted in `Part_B_Direction_D_Reading_Brief.pdf`.
- F. Yang et al., Touch and Go, NeurIPS 2022, CC BY. Dataset used for the proof of concept.
- Recycleye, “Veolia installs AI robot at Southwark facility,” https://recycleye.com/veolia-installs-robot-at-southwark/
- Recycleye, “Fibre Line Use Case,” https://recycleye.com/fibre-line-use-case/
- Circular Online, “Rise of the machines: Waste management technology” (Tom Harrison, Recycleye: the camera sees only what it is pointed at), https://www.circularonline.co.uk/features/rise-of-the-machines-waste-management-technology/
- Recycleye, “FCC Environment HDPE Line Case Study,” https://recycleye.com/fcc-environment-hdpe-line-case-study-2/
- TechFinitive interview with Recycleye (visible-light cameras; lookalike materials spoiling a batch), https://www.techfinitive.com/interviews/ai-robots-and-recycling-waste-how-recycleye-is-making-a-difference/
- Ellen MacArthur Foundation, “Artificial intelligence for recycling: AMP Robotics,” https://www.ellenmacarthurfoundation.org/circular-examples/artificial-intelligence-for-recycling-amp-robotics
