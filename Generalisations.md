This page aims to generalise the tutorial to genomes other than the sample _S. aureus_ JKD6159 genome.



## Perfectibility

In order to get a _perfect_ bacterial genome assembly, you'll probably need two of these three things:
1. A very simple genome: no big repeats, no high-copy-number repeats, no heterogeneity, etc (see [[Pitfalls]]).
2. The input read sets are great: ONT reads are deep, long and accurate, and Illumina reads have nice even depth.
3. Time and effort: trying different methods and comparing results, manually investigating differences in IGV, etc.

For example, if your genome is simple and your read sets are great, you can probably get a perfect assembly without too much time/effort. But if your genome is complex and your read sets are poor, then you might not be able to get a perfect assembly regardless of the time/effort you're willing to put in.