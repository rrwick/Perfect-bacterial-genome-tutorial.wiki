It is often useful to see the differences between two alternative versions of a genome assembly. In particular, I often need to do this during short-read polishing, e.g. when trying to decide if I approve of a change made by a polisher.

For this, I made the [`compare_assemblies.py`](https://github.com/rrwick/Perfect-bacterial-genome-tutorial/blob/main/scripts/compare_assemblies.py) script, which you can find in the [scripts directory](https://github.com/rrwick/Perfect-bacterial-genome-tutorial/tree/main/scripts) of this repo.

```
usage: compare_assemblies.py [--padding PADDING] [--merge MERGE]
                             [--aligner {mappy,edlib}] [-h]
                             assembly_1 assembly_2

Assembly comparison tool
https://github.com/rrwick/Perfect-bacterial-genome-tutorial

Inputs:
  assembly_1               First assembly to compare
  assembly_2               Second assembly to compare

Settings:
  --padding PADDING        Bases of additional sequence to show before/after each change
                           (default: 15)
  --merge MERGE            Changes this close are merged together in the output
                           (default: 30)
  --aligner {mappy,edlib}  Aligner library: mappy has affine-gap, edlib is more robust
                           (default: mappy)

Help:
  -h, --help               Show this help message and exit
```