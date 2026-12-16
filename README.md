<img src="ghost/gap.svg" align="right" width="94" alt="A hand-traced gap in a map of journal readership">

# Epistemics Lab

**How does knowledge move, change names, and sometimes disappear?**

A [Bombadil Labs](https://bombadil-labs.github.io/) research group studying the life of ideas across disciplines and communities. We ask what the records we have can actually tell us about the knowledge we think they represent.

## Start here

- [GHOST](ghost/) asks what happened to cybernetics. Could the word lose prominence while the ideas spread? We start with a map of journal readership and a 75-year series of title searches.
- [Avalanche Monitor](avalanche/) asks when one advance makes many problems tractable. Can we spot that transition before the eventual winners are known?
- [Community Archive](commons/) gives us a smaller setting in which to study vocabulary, participation and transmission. We start with the online community often called TPOT.

All founding analyses are exploratory and await independent review. See [current work](STATE.md), [contributing](CONTRIBUTING.md) and [the study behind the mark](ghost/#the-mark).

## Reproduce the first checks

With Python 3.10 or later, from the repository root:

```sh
python3 ghost/replay.py
python3 -m unittest discover -s tests -v
```

The historical pilot runs offline from recorded aggregates. The community study uses a separate, optional environment and the current eligible export. No social records are distributed here.

## Longer questions

**CONVERGENCE** studies when two communities independently discover equivalent ideas. **NEGATIVE SPACE** investigates how robust apparent gaps are to graph construction. **REFLEX** asks how our own institutional practices shape which ideas we keep. Each needs a way to distinguish the proposed explanation from a plausible rival before becoming an active study.
