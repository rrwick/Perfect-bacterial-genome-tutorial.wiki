Welcome to the **EASY** version of the tutorial. Here you will be given:
* Step-by-step instructions on what to do.
* Exact commands to run.
* Goals for each step in the process.
* Expected results after each step.
* Tips and guidelines along the way.

Assuming your [[required software|Requirements#software]] is installed and working, this should be foolproof!




## Required files

If you haven't already, download the [[sample data]] hybrid Illumina+ONT read set to assemble:
* Paired-end Illumina reads in FASTQ format:
  * `S_aureus_JKD6159_Illumina_1.fastq.gz`: 3.4 million reads, 499 Mbp
  * `S_aureus_JKD6159_Illumina_2.fastq.gz`: 3.4 million reads, 499 Mbp
* Basecalled ONT R10.4 reads in FASTQ format:
  * `S_aureus_JKD6159_ONT_R10.4_guppy_v6.1.7.fastq.gz`: 1.8 million reads, 5.59 Gbp

In the commands below, I'll assume that these files are in a directory called `reads`:
```
reads/S_aureus_JKD6159_Illumina_1.fastq.gz
reads/S_aureus_JKD6159_Illumina_2.fastq.gz
reads/S_aureus_JKD6159_ONT_R10.4_guppy_v6.1.7.fastq.gz
```