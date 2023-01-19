#!/usr/bin/env python3
"""
This script takes a Flye GFA file as input and it tries to extract a single chromosomal sequence.
If it finds one and only one circular sequence of the correct size, it will flip/rotate the
sequence to begin at the provided starting sequence, then output to stdout in FASTA format. The
status (either 'success!' or an error message) is printed to stderr.

Copyright 2022 Ryan Wick (rrwick@gmail.com)

This program is free software: you can redistribute it and/or modify it under the terms of the GNU
General Public License as published by the Free Software Foundation, either version 3 of the
License, or (at your option) any later version. This program is distributed in the hope that it
will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. You should
have received a copy of the GNU General Public License along with this program. If not, see
<https://www.gnu.org/licenses/>.
"""

import argparse
import sys


def get_arguments():
    parser = argparse.ArgumentParser(description='Flye assembly chromosome extractor')
    parser.add_argument('gfa', type=str,
                        help='Filename of Canu assembly in GFA format')
    parser.add_argument('--min', type=int, required=True,
                        help='Minimum acceptable chromosome length')
    parser.add_argument('--max', type=int, required=True,
                        help='Maximum acceptable chromosome length')
    parser.add_argument('--start', type=str, required=True,
                        help='Sequence for strand/start normalisation')
    args = parser.parse_args()
    return args


def main():
    args = get_arguments()
    contigs, circular = load_gfa(args.gfa)
    chromosome_seq = find_chromosome_seq(contigs, circular, args.min, args.max)
    chromosome_seq = rotate_to_starting_seq(chromosome_seq, args.start)
    print('success!', file=sys.stderr)
    seq_name = args.gfa.replace('.gfa', '')
    print(f'>{seq_name}')
    print(chromosome_seq)


def load_gfa(filename):
    """
    Returns contigs as a list of (name, sequence) tuples. Also returns a set of the contig names
    which are circular (containing a circularising link and no other links).
    """
    assert filename.endswith('.gfa')
    contigs = []
    circular, not_circular = set(), set()
    with open(filename, 'rt') as gfa:
        for line in gfa:
            parts = line.strip().split('\t')
            if parts[0] == 'S':  # segment line
                name = parts[1]
                seq = parts[2]
                contigs.append((name, seq))
            elif parts[0] == 'L':  # link line
                seg_1, strand_1 = parts[1], parts[2]
                seg_2, strand_2 = parts[3], parts[4]
                if seg_1 == seg_2 and strand_1 == strand_2:
                    circular.add(seg_1)
                else:
                    not_circular.add(seg_1)
                    not_circular.add(seg_2)
    circular = circular - not_circular
    return contigs, circular


def find_chromosome_seq(contigs, circular, min_size, max_size):
    good_seqs = [seq for name, seq in contigs
                 if name in circular and min_size <= len(seq) <= max_size]
    if len(good_seqs) == 0:
        print('no circular contig of appropriate size', file=sys.stderr)
        quit()
    if len(good_seqs) > 1:
        print('multiple circular contigs of appropriate size', file=sys.stderr)
        quit()
    return good_seqs[0]


def rotate_to_starting_seq(forward_seq, starting_seq):
    reverse_seq = reverse_complement(forward_seq)

    start_in_forward = starting_seq in forward_seq
    start_in_reverse = starting_seq in reverse_seq

    if start_in_forward and start_in_reverse:
        print('starting sequence in both strands', file=sys.stderr)
        quit()
    if not start_in_forward and not start_in_reverse:
        print('starting sequence in neither strand', file=sys.stderr)
        quit()

    seq = forward_seq if start_in_forward else reverse_seq
    assert starting_seq in seq

    start_count = seq.count(starting_seq)
    if start_count > 1:
        print('multiple starting sequences', file=sys.stderr)
        quit()

    start_pos = seq.find(starting_seq)
    rotated_seq = seq[start_pos:] + seq[:start_pos]
    assert len(rotated_seq) == len(seq)
    return rotated_seq


REV_COMP_DICT = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G', 'a': 't', 't': 'a', 'g': 'c', 'c': 'g',
                 'R': 'Y', 'Y': 'R', 'S': 'S', 'W': 'W', 'K': 'M', 'M': 'K', 'B': 'V', 'V': 'B',
                 'D': 'H', 'H': 'D', 'N': 'N', 'r': 'y', 'y': 'r', 's': 's', 'w': 'w', 'k': 'm',
                 'm': 'k', 'b': 'v', 'v': 'b', 'd': 'h', 'h': 'd', 'n': 'n', '.': '.', '-': '-',
                 '?': '?'}


def complement_base(base):
    try:
        return REV_COMP_DICT[base]
    except KeyError:
        return 'N'


def reverse_complement(seq):
    return ''.join([complement_base(x) for x in seq][::-1])


if __name__ == '__main__':
    main()
