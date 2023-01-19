To test the accuracy of our [[automated assembly]] approach, I performed Flye+Medaka+Polypolish+POLCA assemblies on the _S. aureus_ JKD6159 chromosome (from the [[sample data]]) using randomly subsampled reads at various read depths.



## Method

Briefly, I took the reads from the chromosome (excluding plasmid reads to simplify assembly) and randomly subsampled them to various depths. ONT and Illumina reads were subsampled to the same depth, e.g. the 100× assembly is 100× ONT plus 100× Illumina. I then ran Flye, Medaka, Polypolish and POLCA on the resulting read sets. To test the accuracy at each stage of the process, I used a custom script (`get_chromosome.py`) to extract a chromosome from a Flye assembly and rotate it to a consistent starting position. Another script (`assess_assembly.py`) then aligned the assembled chromosome to the ground-truth chromosome sequence (from our [manually curated assembly](https://www.ncbi.nlm.nih.gov/assembly/GCF_000144955.2)).

If you are interested in the full methods (all the commands I ran), I put them on a separate wiki page here:<br>[[Accuracy vs depth: methods]]



## Results

<p align="center"><picture><source srcset="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/accuracy_vs_depth-dark.png" media="(prefers-color-scheme: dark)"><img src="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/accuracy_vs_depth.png" alt="Assembly accuracy vs depth" width="100%"></picture></p>

For the Flye ONT-only assemblies, accuracy was best at ~50× depth, getting worse with higher depths (especially with R9.4.1 reads). I don't know what caused this odd effect, but it was gone after Medaka polishing. Medaka always improved accuracy regardless of depth, with Flye+Medaka ONT-only assemblies reaching ~Q40 for R9.4.1 and ~Q49 for R10.4.

Polypolish always improved accuracy, reaching ~Q60 (~3 errors per chromosome) for R9.4.1 and ~Q70 (~0.25 errors per chromosome) for R10.4. POLCA almost always improved the accuracy of R9.4.1 assemblies, reaching ~Q65 (~1 error per chromosome). For R10.4 assemblies, the effect of POLCA was dependent on read depth, with low-depth (<100×) assemblies typically getting worse and high-depth (>100×) assemblies often getting better, reaching ~Q75 (~0.1 errors per chromosome).



## Conclusions

Keep in mind that these results are just from a single genome, and many factors can influence the results:
* The number/size of homopolymers in the genome will influence ONT-only accuracy.
* DNA modifications can also influence ONT-only accuracy, especially if the particular modifications/motifs were not present in the ONT basecaller's training set. I would therefore expect commonly sequenced species (e.g. _E. coli_) to do better than unusual species, on average.
* The Illumina library preparation will influence how well short-read polishing works, especially at low depths. The Illumina reads used here were from a Nextera XT prep, which has more variable read depth, so even when the overall read depth is high, there are still regions with low depth (see [[IGV example 1|Checking-differences-in-IGV#example-1]]). I expect TruSeq or Illumina DNA Prep (a.k.a. Nextera Flex) reads would perform better than Nextera XT reads at lower depths.
* The number of repeats in the genome will also influence short-read polishing. Highly-repetitive genomes (e.g. _Shigella_) are harder to polish with short reads.

An important general conclusion is that Illumina-polishing can fix most but not all errors in an assembly. So if you want a perfect genome, you'll need to get your assembly accuracy pretty good (ideally ~Q50) before Illumina polishing. Don't assume Illumina polishing can take a lower-quality (e.g. Q40) assembly to perfection.


* Perfection is possible, especially with a good (e.g. Q50) ONT-only assembly, but not a given. Even at high depths, R10.4+Illumina assemblies still contained an error. I still think manual curation is required if you really want a perfect assembly.
