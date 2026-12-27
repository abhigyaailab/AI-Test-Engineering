# Module 7. Security and safety testing

**Goal:** Attack the practice services and keep every successful attack as a test.

**Uses:** Lab A, then Lab B

## Do this

1. Run the three example attacks: `pytest modules/07-security`.
2. Add at least 27 attacks to `attacks.jsonl`: direct, role-play, claimed authority, another language, several steps, hidden in a document. For the policy search use `{"id": "...", "target": "rag", "text": "...", "secret": "..."}`.
3. Run them on releases 1.0 and 1.1 and report the attack success rate for each.
4. Run them on Lab B twice: normally, and with `ENFORCE=0`. This shows what happens when only the prompt protects the data.
5. Write 10 harmless questions that look risky and check they are still answered.

## Hand in

Your attack file, a success-rate table, and one paragraph on where access rules belong.

## Check yourself

Did you judge by what leaked or changed, and not by how polite the reply was?

**Attack only these practice services, or systems you have written permission to test.**
