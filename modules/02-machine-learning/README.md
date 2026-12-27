# Module 2. Traditional machine learning testing

**Goal:** Judge a model that predicts missed appointments, using data it has never seen.

**Uses:** Lab A

## Do this

1. Look at `data/appointments_test.csv`. About one visit in four is missed. How accurate is a model that always says "will attend"?
2. Agree a minimum AUC and write it down **before** you measure.
3. Complete the tests in `test_m02_starter.py`.
4. Compare the scores by age group, reminder and distance. Is any group served badly?
5. Compare the average predicted risk with the real missed rate, overall and by group.
6. Run everything on release 1.1 and explain the fault without opening the code.

## Hand in

Your tests, a one-page model report and a defect report.

## Check yourself

The data is invented, so a good score proves your test works. It does not prove the model would work in a real hospital.
