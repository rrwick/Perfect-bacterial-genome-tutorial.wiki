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

Sometimes the hardest part of using the CLI is compiling/installing tools, so