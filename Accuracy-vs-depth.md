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
  * Illumina prep type. These were Nextera XT reads, which has variable read depth. So even though the mean read depth might be 100×, there are still regions with less than 10× depth (see IGV example). I expect TruSeq or Nextera Flex reads would perform better at lower depths.
* I expect other genomes would show a similar pattern, but the specific accuracies and depths might differ.
* Important general conclusion: Illumina-polishing can fix most but not all errors. Mainly due to repeats. So if you want a _perfect_ genome, you'll need to get your assembly accuracy pretty good (ideally ~Q50) _before_ Illumina polishing. Don't assume Illumina polishing can take a lower-quality (e.g. Q40) assembly to reach perfection.
* Perfection is possible, especially with a good (e.g. Q50) ONT-only assembly, but not a given. Even at high depths, R10.4+Illumina assemblies still contained an error. I still think manual curation is required if you really want a perfect assembly.
