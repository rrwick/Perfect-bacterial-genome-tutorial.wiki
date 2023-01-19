To test the accuracy of our [[automated assembly]] approach, we performed Flye+Medaka+Polypolish+POLCA assemblies on the _S. aureus_ JKD6159 chromosome (from the [[sample data]] genome) using randomly subsampled reads at various read depths.



## Method

* Same read depth for both types
* Used chromosome-only reads to make assembly easier.
* Check accuracy at each stage
* Wrote a `get_chromosome.py` script to extract a chromosome from a Flye assembly and rotate it to a consistent starting position.
* Wrote an `assess_assembly.py` script to align to the ground-truth chromosome sequence (our manually curated assembly).

If you are interested in the full methods (all the commands I ran), I put them on a separate wiki page here:<br>[[Accuracy vs depth: methods]]



## Results

<p align="center"><picture><source srcset="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/accuracy_vs_depth-dark.png" media="(prefers-color-scheme: dark)"><img src="https://github.com/rrwick/Perfect-bacterial-genome-tutorial/wiki/images/accuracy_vs_depth.png" alt="Assembly accuracy vs depth" width="100%"></picture></p>

For the Flye ONT-only assemblies, accuracy was best at ~50× depth, getting worse with higher depths (especially with R9.4.1 reads). I don't know what caused this odd effect, but it was gone after Medaka polishing. Medaka always improved accuracy regardless of depth, with Flye+Medaka ONT-only assemblies reaching ~Q40 for R9.4.1 and ~Q49 for R10.4.

Polypolish always improved accuracy, reaching ~Q60 (~3 errors per genome) for R9.4.1 and ~Q70 (~0.25 errors per genome) for R10.4. POLCA almost always improved the accuracy of R9.4.1 assemblies, reaching ~Q65 (~1 error per genome). For R10.4 assemblies, the effect of POLCA was dependent on read depth, with low-depth (<100×) assemblies typically getting worse and high-depth (>100×) assemblies often getting better, reaching ~Q75 (~0.1 errors per genome).



## Conclusions

* These results are from just one genome, and a lot of factors can influence the results:
  * number/size of homopolymers
  * methylation (and whether it's in the basecaller training set)
  * Illumina prep type.
* I expect other genomes would show a similar pattern, but the specific accuracies and depths might differ.
* ONT depth is very important for accuracy up to ~50× depth, after which more read don't help much. However, this is only regarding sequence accuracy, so I still recommend aiming high (e.g. 200× depth) because it can assist with the Trycycler assembly stage (not tested here).
* Illumina depth was also important, but there were Nextera XT reads, which has variable read depth. So even though the mean read depth might be 100×, there are still regions with less than 10× depth. I suspect this is why high Illumina read depth helped here - the benefit was coming from regions of relative low depth. So I expect TruSeq or Nextera Flex reads to plateau at lower depths.
* Perfection is possible, especially with R10.4 reads, but not a given. Even at high depths, R10.4+Illumina assemblies still contained an error.


