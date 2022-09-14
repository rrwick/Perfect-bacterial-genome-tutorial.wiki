Welcome to the **MEDIUM** version of the tutorial. Here you will be given:
* Moderately detailed instructions on what to do.
* Goals for each step in the process.
* Expected results after each step.
* Tips and guidelines along the way.




## Required files

If you haven't already, download the [[sample data]] hybrid Illumina+ONT read set to assemble:
* Paired-end Illumina reads in FASTQ format:
  * `S_aureus_JKD6159_Illumina_1.fastq.gz`: 3.4 million reads, 499 Mbp
  * `S_aureus_JKD6159_Illumina_2.fastq.gz`: 3.4 million reads, 499 Mbp
* Basecalled ONT R10.4 reads in FASTQ format:
  * `S_aureus_JKD6159_ONT_R10.4_guppy_v6.1.7.fastq.gz`: 1.8 million reads, 5.59 Gbp



## Read QC

The goal of read QC is to discard low-quality reads and/or trim off low-quality regions of reads. This will make them easier to use in later steps (assembly and polishing).

For Illumina read QC, use [fastp](https://github.com/OpenGene/fastp) to remove adapters and trim off low-quality bases. Its default settings work well, so you just need to give it input and output files. Note that some paired-end reads become orphaned during QC, i.e. their corresponding read is discard so they are no longer part of a pair. This shouldn't be very many of these, so I like to save the orphaned reads into a file, confirm that it's a small proportion of the read, then discard them.
