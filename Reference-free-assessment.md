If you don't have a reliable reference sequence, how can you gauge the quality of your assembly? In particular, how can you compare two alternative versions of an assembly (e.g. before and after polishing) to see which is likely to be better? 

A common scenario is at the long-read polishing stage. Imagine you've done a Trycycler assembly and polished with Medaka, and you want to see if Medaka made the assembly better or worse. If Medaka made it better, then you should use the Trycycler+Medaka assembly in subsequent polishing. But if Medaka made it worse, then you should use the Trycycler assembly.

Manually [[checking differences in IGV]] is a thorough way to do this, and it is well-suited to the final stages of short-read polishing, where you want to clean up every last error. However, this is quite laborious, so a more broad-brush-stroke approach is better for simple A-vs-B assembly assessment. This page describes two approaches you can use: ALE and Prodigal.
