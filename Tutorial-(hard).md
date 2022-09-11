Welcome to the **HARD** version of the tutorial. Here you will be given:
* High-level instructions on what to do.
* Goals for each step in the process.

And that's it – no hand holding here!




## Required files

If you haven't already, get a hybrid Illumina+ONT read set to assemble:
* Paired-end Illumina reads in FASTQ format
* ONT reads in either FASTQ format (basecalled) or fast5/pod5 format (raw)

You can use the [[sample data]] – either the R10.4 or R9.4.1 reads will work. Or you can use your own reads if they meet [[the requirements|Requirements]].






## ONT basecalling

Your ONT reads are already in FASTQ format, you can skip this step. If your ONT reads are in fast5/pod5 format, read on.

For ONT basecalling, I recommend using the latest version of their production basecaller. At the time of writing, this is Guppy (available on the [ONT community site](https://community.nanoporetech.com)), though it may be replaced by [Dorado](https://github.com/nanoporetech/dorado) in the future. Use the basecalling model which matches your pore/chemistry, and choose the highest-accuracy option (probably called 'super' or 'sup'). Basecalling is computationally intensive and will require a computer with a big GPU.

If your sequencing run used barcodes, Guppy can trim these as it basecalls. (`--trim_barcodes`). This also trims adapters sequences (which are outside barcodes).

Depending on the settings used, Guppy may have produced multiple FASTQ files for your isolate. If so, combine these into a single FASTQ.




## Read QC

Illumina read QC is pretty easy – just run [fastp](https://github.com/OpenGene/fastp) (or a similar tool) to remove adapters and trim off low-quality bases. Assuming nothing is wrong with your Illumina read set, this should only remove a small fraction of the bases, so you post-QC Illumina read set should be almost as big as your pre-QC Illumina read set.

For ONT read QC, I recommended throwing out reads too short to be useful. A low threshold (e.g. discarding reads below 1 kbp) will ensure that any small plasmid reads are retained. If your pre-QC read set has a poor N50, a higher threshold (e.g. 10 kbp) may be appropriate, but small plasmids might be excluded. There is a trade-off between post-QC depth and N50: low thresholds favour depth and high thresholds favour N50. Both depth and N50 are important for assembly, so choose a value appropriate for your reads – e.g. if you have plenty of depth you can use a higher threshold.

I also recommended discarding the lowest quality ONT reads. You can rely on the ONT sequencer/basecaller to do this filtering (e.g. only using 'pass' reads and not 'fail' reads). Or you can use [Filtlong](https://github.com/rrwick/Filtlong), e.g. `--keep_percent 90` will discard the worst (according to Filtlong's algorithm) 10% of reads.

At this point you should have post-QC Illumina reads (in two FASTQ files) and post-QC ONT reads (in one FASTQ file).




## Trycycler assembly

## Medaka polishing

## Polypolish polishing

## Other short-read polishing

## Finalisation

