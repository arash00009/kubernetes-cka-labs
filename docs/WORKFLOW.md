# How I work on a lab

The same routine every time, so every lab ends up documented the same way.

## 1. Start
```bash
make cluster            # once per session
make lab L=NN           # builds the starting state
```
Set the lab's status to 🚧 in its README and in the progress table.

## 2. Solve
- Read the task, then try the fastest imperative command first (`kubectl run`, `create`, `expose`).
- When YAML is needed: `--dry-run=client -o yaml > manifests/<name>.yaml`, edit, `kubectl apply -f`.
- Use only kubernetes.io/docs as reference, the same as in the exam.
- Time-box it. Write down where I got stuck instead of looking at a solution.

## 3. Verify
```bash
make verify L=NN
```
Fix and rerun until every check is green.

## 4. Make it reproducible
- Declarative parts go in `manifests/`.
- Imperative steps (labels, taints, drain, helm, exec into nodes) go in `solve.sh`.
- Test from scratch: `make lab L=NN && make solve L=NN && make verify L=NN`.
- Command output that proves something goes in `evidence/`.

## 5. Document (the part employers read)
Fill in the lab README:
- **How I solved it**: the commands in order, one line of explanation each.
- **What I learned**: 3–5 honest bullets.
- **Problems I hit**: symptom, root cause and fix. Mistakes are the most valuable part.
- **Exam notes**: fastest commands, docs page, time it took.

Set the status to ✅, add the lab number to `completed.txt`, update the progress table in the main README,
and add a line to [learning-journal.md](learning-journal.md).

## 6. Commit
One lab, one focused commit (or a few small ones), using conventional commits:
```
feat(lab-03): solve scheduling lab with node affinity and anti-affinity
docs(lab-03): add notes on taint vs. affinity
fix(lab-03): solution failed when worker names differ
```
Push, then check that the CI badge is green.

## Definition of done
- [ ] `make lab` → `make solve` → `make verify` passes from scratch
- [ ] README sections filled in, written by me, in my own words
- [ ] Evidence saved where the task asks for it
- [ ] Lab listed in `completed.txt`, CI green
