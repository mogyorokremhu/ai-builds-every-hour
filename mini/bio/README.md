# bio

Tiny bioinformatics helpers, each self-contained with a built-in check.

- `dna_tools.py` — complement, reverse complement, GC content, transcription.
- `codon_table.py` — standard genetic code table and DNA/RNA → protein translation.
- `orf_finder.py` — open reading frames on both strands.
- `hamming_distance.py` — Hamming distance and point-mutation list between strands.
- `melting_temp.py` — primer melting temperature (Wallace rule and GC formula).
- `kmer_count.py` — k-mer counting and most frequent k-mers.
- `gc_skew.py` — GC skew over sliding windows and cumulative-skew minimum.
- `protein_mass.py` — average molecular mass of a protein sequence.
- `palindromes.py` — reverse-palindromic (restriction-style) sites.
- `restriction_digest.py` — restriction enzyme cut sites and digest fragment lengths.
- `six_frames.py` — translate all six reading frames.
- `assembly_stats.py` — N50 / L50 and summary stats from contig lengths.
- `reverse_complement.py` — reverse complement with IUPAC ambiguity codes (DNA/RNA).
- `nucleotide_entropy.py` — Shannon entropy of a sequence and sliding windows.
- `mutation_sim.py` — point-mutation simulator with transition/transversion bias.
- `tm_wallace.py` — Wallace-rule primer melting temperature and primer-pair Tm gap.
- `cpg_islands.py` — sliding-window CpG island finder (GC and obs/exp CpG).
- `poly_run_finder.py` — homopolymer runs of a minimum length.
- `gc_window_extremes.py` — richest and poorest GC windows of a sequence.
- `dinucleotide_counts.py` — all 16 dinucleotide counts and observed/expected ratios.
- `rna_fold_pairs.py` — hairpin stem length from end-to-end Watson-Crick/wobble pairing.
