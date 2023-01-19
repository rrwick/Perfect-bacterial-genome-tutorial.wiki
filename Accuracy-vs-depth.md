To test the accuracy of our [[automated assembly]] approach, we performed Flye+Medaka+Polypolish+POLCA assemblies on the _S. aureus_ JKD6159 chromosome (from the [[sample data]] genome) using randomly subsampled reads at various read depths.

## Method

## Results

<p align="center"><picture><source srcset="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/accuracy_vs_depth-dark.png" media="(prefers-color-scheme: dark)"><img src="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/accuracy_vs_depth.png" alt="Assembly accuracy vs depth" width="100%"></picture></p>

Medaka always improved accuracy regardless of depth, with ONT-only assemblies (Flye+Medaka) reaching ~Q40 for R9.4.1 and ~Q49 for R10.4. Polypolish always improved accuracy, reaching ~Q60 (~3 errors per genome) for R9.4.1 and ~Q70 (~0.25 errors per genome) for R10.4. POLCA almost always improved the accuracy of R9.4.1 assemblies, reaching ~Q65 (~1 error per genome). For R10.4 assemblies, the effect of POLCA was dependent on read depth, with low-depth (<100×) assemblies typically getting worse and high-depth (>100×) assemblies often getting better, reaching ~Q75 (~0.1 errors per genome).