This page shows some details about the ONT runs that generated the [[sample data]].

## R9.4.1

This run was done on a previously used and washed flowcell. So while the flowcell didn't perform well by new-flowcell standards, it was more than enough for a single isolate with a 2.8 Mbp genome.

Here is the run's yield over time:
<p align="center"><picture><source srcset="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R9.4.1_yield_over_time-dark.png" media="(prefers-color-scheme: dark)"><img src="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R9.4.1_yield_over_time.png" alt="R9.4.1 run - yield over time" width="65%"></picture></p>

And here is a plot of the identity and length for the reads. Each dot is a read, and the marginal distributions are shown on the top and right sides:
<p align="center"><picture><source srcset="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R9.4.1_identity_length-dark.png" media="(prefers-color-scheme: dark)"><img src="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R9.4.1_identity_length.png" alt="R9.4.1 reads - identity and length" width="80%"></picture></p>

A peak in the read-length distribution is visible between 20 and 21 kbp, corresponding to the 20.7 kbp plasmid in the genome. These are full-plasmid reads where the plasmid DNA was broken once (changed from circular to linear) and sequenced entirely.



## R10.4

This run was done using a new flowcell, so it generated more reads than the R9.4.1 run. However, since R10.4 pores run at a slower speed than R9.4.1 pores (~250 bp/sec vs ~450 bp/sec), the yield is lower than a run would be on a new R9.4.1 flowcell.

Here is the run's yield over time:
<p align="center"><picture><source srcset="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R10.4_yield_over_time-dark.png" media="(prefers-color-scheme: dark)"><img src="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R10.4_yield_over_time.png" alt="R10.4 run - yield over time" width="65%"></picture></p>

And here is a plot of the identity and length for the reads. Each dot is a read, and the marginal distributions are shown on the top and right sides:
<p align="center"><picture><source srcset="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R10.4_identity_length-dark.png" media="(prefers-color-scheme: dark)"><img src="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/R10.4_identity_length.png" alt="R10.4 reads - identity and length" width="80%"></picture></p>

As was the case for the R9.4.1 run, the plasmid peak is present in this run's read-length distribution, though it's a bit harder to see here. There is also a small peak at 43 kbp, corresponding to a phage in this genome which was sometimes present in a separate circular form.

The N50 for the R10.4 run was relatively poor (~4.2 kbp), but the high yield (5.6 Gbp) allowed for [[aggressive read QC in the tutorial|Tutorial (easy)#read-qc]] to improve the post-QC N50.