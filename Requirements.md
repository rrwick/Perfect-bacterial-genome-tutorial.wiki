## Skills

This tutorial was written with the assumption that you have some Linux (or Unix or Mac) [CLI](https://en.wikipedia.org/wiki/Command-line_interface) skills. You should be able to navigate directories, run tools, use the pipe, etc.

If this makes sense to you:
```bash
cat full_file.tsv | grep "query" > filtered_file.tsv
```
Then you should be good to go!



## Data

You'll need a good hybrid read set of both Illumina and ONT reads to assemble. Visit the [[Sample data]] page to download a nice _S. aureus_ hybrid read set. The [[easy|Tutorial (easy)]] and [[medium|Tutorial (medium)]] versions of the tutorial assume that you are using this sample data set, while the [[hard|Tutorial (hard)]] version is more general and can be done with any good read set.

What do I mean by 'good' and how good must your reads be? In order to get a _perfect_ bacterial genome assembly, your reads should be deep: ideally 200× or more for both Illumina and ONT. And your ONT reads should be long (ideally an N50 of 15 kbp or more). If your data doesn't meet this high standard, you can certainly still follow the tutorial, but it might be harder, and you might not be able to assemble your genome to zero-error perfection.



## Software

You'll need a lot of command-line tools installed to do this tutorial, and as every bioinformatician knows, installing software can often be the hardest part! Here's a list of what you'll need with some brief notes (I won't provide detailed installation instructions here – you'll need to consult each tool's page). A lot of these tools are available on [Bioconda](https://bioconda.github.io), which can make installation much easier.

* [Trycycler](https://github.com/rrwick/Trycycler)
* [minimap2](https://github.com/lh3/minimap2). Like all of Heng Li's amazing tools, this is easy to compile: just clone and make, and you'll get a single executable file.
* Required long-read assemblers (my favourites):
  * [Flye](https://github.com/fenderglass/Flye).
  * [Raven](https://github.com/lbcb-sci/raven).
  * [miniasm](https://github.com/lh3/miniasm) and [Minipolish](https://github.com/rrwick/Minipolish).
* Additional long-read assemblers (optional):
  * [Canu](https://github.com/marbl/canu). Makes good assemblies, but it's slow.
  * [NECAT](https://github.com/xiaochuanle/NECAT). Makes good assemblies, but it's a pain to run.
  * [NextDenovo](https://github.com/Nextomics/NextDenovo) and [NextPolish](https://github.com/Nextomics/NextPolish). Makes good assemblies, but it's a pain to run.
  * [Redbean](https://github.com/ruanjue/wtdbg2). Very fast, but its assemblies can be sloppy.
  * [Shasta](https://github.com/chanzuckerberg/shasta). Very fast, but its assemblies can be sloppy.
