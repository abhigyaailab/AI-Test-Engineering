# Module 3. Deep learning testing

**Goal:** Find faults in image services that a plain accuracy score can hide.

**Uses:** Lab A

## Do this

1. **Warm-up, no download:** test the handwritten digit reader. Complete `test_faint_scans_lower_the_confidence`.
2. **Train the blood cell network once:** `pip install -r requirements-train.txt`, then `python scripts/train_blood_cnn.py`. It downloads about 36 MB. Restart Lab A.
3. Complete the blood cell tests: accuracy, small model against full model, blur and noise.
4. Measure recall for each of the eight cell types. Which is weakest?
5. Swap the red and blue values of an image yourself. What happens to the label and the confidence?
6. Run everything on release 1.1. There is more than one fault here.

## Hand in

Your tests, a recall table for the eight cell types and your defect reports.

## Check yourself

Why did the digit accuracy not reveal the problem?

BloodMNIST is for teaching and research, not for clinical use. See `NOTICE.md`.
