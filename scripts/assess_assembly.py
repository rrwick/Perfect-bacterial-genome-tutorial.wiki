#!/usr/bin/env python3
"""
This script assesses the accuracy of an assembly by aligning to a reference sequence.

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
import edlib
import gzip
import math
import re
import sys


def get_arguments():
    parser = argparse.ArgumentParser(description='Assembly assessor')

    parser.add_argument('--header', action='store_true',
                        help='Print the header line and quit')
    parser.add_argument('-a', '--assembly', type=str,
                        help='Assembly to assess')
    parser.add_argument('-r', '--reference', type=str,
                        help='Reference genome(s)')

    args = parser.parse_args()
    return args


def main():
    args = get_arguments()
    if args.header:
        print_header_and_exit()

    assembly_seq, ref_seq = load_sequences(args.assembly, args.reference)
    assembly_length, ref_length = len(assembly_seq), len(ref_seq)

    expanded_cigar, _ = align_assembly_to_ref(assembly_seq, ref_seq)

    errors, aligned_length = characterise_errors(expanded_cigar, assembly_seq, ref_seq)

    overall_errors = count_errors(errors)
    overall_identity = error_count_to_identity(overall_errors, aligned_length)
    overall_qscore = identity_to_qscore(overall_identity)

    substitutions = sum(e.count('X') for e in errors)
    insertions = sum(e.count('I') for e in errors)
    deletions = sum(e.count('D') for e in errors)
    assert substitutions + insertions + deletions == overall_errors

    homopolymer_errors = count_errors([e for e in errors if 'h' in e])
    nonhomopolymer_errors = count_errors([e for e in errors if 'h' not in e])
    assert homopolymer_errors + nonhomopolymer_errors == overall_errors

    worst_100_bp_identity, worst_100_bp_location = \
        get_worst_window_identity(expanded_cigar, 100)
    worst_1000_bp_identity, worst_1000_bp_location = \
        get_worst_window_identity(expanded_cigar, 1000)

    results = [args.reference, args.assembly,
               str(ref_length), str(assembly_length),
               str(overall_errors), format_identity(overall_identity), overall_qscore,
               str(substitutions), str(insertions), str(deletions),
               str(homopolymer_errors), str(nonhomopolymer_errors),
               f'{worst_100_bp_identity:.0f}%', str(worst_100_bp_location),
               f'{worst_1000_bp_identity:.1f}%', str(worst_1000_bp_location)]

    print('\t'.join(results))
    print('', file=sys.stderr)


def print_header_and_exit():
    print('\t'.join(['ref_filename', 'assembly_filename',
                     'ref_length', 'assembly_length',
                     'errors', 'identity', 'qscore',
                     'substitutions', 'insertions', 'deletions',
                     'homopolymer_errors', 'non_homopolymer_errors',
                     'worst_100_bp_identity', 'worst_100_bp_location',
                     'worst_1000_bp_identity', 'worst_1000_bp_location']))
    sys.exit()



def load_sequences(assembly_filename, reference_filename, quiet=False):
    if not quiet:
        print('', file=sys.stderr)
    if assembly_filename is None:
        sys.exit('Error: an assembly filename is required')
    if reference_filename is None:
        sys.exit('Error: a reference filename is required')
    
    if not quiet:
        print('Loading assembly sequence:  ', file=sys.stderr, end='')
    assembly = load_fasta(assembly_filename)
    if len(assembly) == 0:
        sys.exit(f'\nError: no sequences in {assembly_filename}')
    if len(assembly) > 1:
        sys.exit(f'\nError: {assembly_filename} has more than one sequence')
    assembly_seq = assembly[0]
    if not quiet:
        print(f'{len(assembly_seq):,} bp', file=sys.stderr)

    if not quiet:
        print('Loading reference sequence: ', file=sys.stderr, end='')
    ref = load_fasta(reference_filename)
    if len(ref) == 0:
        sys.exit(f'\nError: no sequences in {reference_filename}')
    if len(ref) > 1:
        sys.exit(f'\nError: {reference_filename} has more than one sequence')
    ref_seq = ref[0]
    if not quiet:
        print(f'{len(ref_seq):,} bp', file=sys.stderr)

    return assembly_seq, ref_seq


def align_assembly_to_ref(assembly_seq, ref_seq, quiet=False):
    if not quiet:
        print('', file=sys.stderr)
        print('Aligning assembly to reference:', file=sys.stderr)
    result = edlib.align(assembly_seq, ref_seq, mode='NW', task='path')
    cigar = result['cigar']
    expanded_cigar = get_expanded_cigar(cigar)
    
    matches = expanded_cigar.count('=')
    mismatches = expanded_cigar.count('X')
    insertions = expanded_cigar.count('I')
    deletions = expanded_cigar.count('D')
    error_count = mismatches + insertions + deletions
    
    if not quiet:
        print(f'  matches:    {matches:,}', file=sys.stderr)
        print(f'  mismatches: {mismatches:,}', file=sys.stderr)
        print(f'  insertions: {insertions:,}', file=sys.stderr)
        print(f'  deletions:  {deletions:,}', file=sys.stderr)
        print(f'  identity:   {100.0*matches/len(expanded_cigar):.5f}%', file=sys.stderr)

    return expanded_cigar, error_count


def characterise_errors(expanded_cigar, assembly_seq, ref_seq):
    """
    This function returns a list of strings which characterise the errors in the assembly. They
    are in this format {ref_pos}-{cigar}, and they have an 'h' appended if they are a homopolymer
    indel error.
    """
    aligned_assembly_seq, aligned_ref_seq, expanded_cigar = \
        align_seqs(expanded_cigar, assembly_seq, ref_seq)

    errors = []
    e_pos, e_pos_ref, e_assembly, e_ref, e_cigar = None, None, None, None, None

    ref_i = 0
    for i, c in enumerate(expanded_cigar):
        if c == '=' and e_assembly is None:  # not in an error - nothing to do
            pass
        elif c == '=' and e_assembly is not None:  # finishing an error
            errors.append((e_pos, e_pos_ref, e_assembly, e_ref, e_cigar))
            e_pos, e_pos_ref, e_assembly, e_ref, e_cigar = \
                None, None, None, None, None
        elif c != '=' and e_assembly is None:  # starting an error
            e_pos = i
            e_pos_ref = ref_i
            e_assembly = aligned_assembly_seq[i]
            e_ref = aligned_ref_seq[i]
            e_cigar = c
        elif c != '=' and e_assembly is not None:  # continuing an error
            e_assembly += aligned_assembly_seq[i]
            e_ref += aligned_ref_seq[i]
            e_cigar += c
        if c == '=' or c == 'X' or c == 'D':
            ref_i += 1
    if e_assembly is not None:
        errors.append((e_pos, e_pos_ref, e_assembly, e_ref, e_cigar))
    assert ref_i == len(ref_seq)

    error_strings = []
    for e_pos, e_pos_ref, e_assembly, e_ref, e_cigar in errors:
        cigar_types = set(e_cigar)
        if cigar_types == {'D'} or cigar_types == {'I'}:  # simple indel
            homopolymer = is_indel_homopolymer(e_pos, len(e_cigar), aligned_assembly_seq,
                                               aligned_ref_seq)
        else:
            homopolymer = False
        error_string = f'{e_pos_ref}-{e_cigar}'
        if homopolymer:
            error_string += 'h'
        error_strings.append(error_string)

    aligned_length = len(aligned_assembly_seq)
    return error_strings, aligned_length


def count_errors(error_strings):
    count = 0
    for e in error_strings:
        cigar = e.split('-')[1]
        cigar = cigar.replace('r', '').replace('h', '')
        assert set(cigar).issubset({'I', 'X', 'D'})
        count += len(cigar)
    return count


def align_seqs(expanded_cigar, assembly_seq, ref_seq):
    aligned_assembly_seq, aligned_ref_seq = [], []
    i, j = 0, 0
    for c in expanded_cigar:
        if c == '=':
            assert assembly_seq[i] == ref_seq[j]
            aligned_assembly_seq.append(assembly_seq[i])
            aligned_ref_seq.append(ref_seq[j])
            i += 1
            j += 1
        elif c == 'X':
            assert assembly_seq[i] != ref_seq[j]
            aligned_assembly_seq.append(assembly_seq[i])
            aligned_ref_seq.append(ref_seq[j])
            i += 1
            j += 1
        elif c == 'I':
            aligned_assembly_seq.append(assembly_seq[i])
            aligned_ref_seq.append('-')
            i += 1
        elif c == 'D':
            aligned_assembly_seq.append('-')
            aligned_ref_seq.append(ref_seq[j])
            j += 1
    
    aligned_ref_seq = ''.join(aligned_ref_seq)
    aligned_assembly_seq = ''.join(aligned_assembly_seq)
    assert len(aligned_ref_seq) == len(aligned_assembly_seq)

    return aligned_assembly_seq, aligned_ref_seq, expanded_cigar


def error_count_to_identity(error_count, length):
    try:
        return 100.0 * (length - error_count) / length
    except ZeroDivisionError:
        return None


def format_identity(identity):
    if identity is None:
        return ''
    else:
        return f'{identity:.9f}%'


def identity_to_qscore(percent_identity):
    if percent_identity is None:
        return ''
    if percent_identity == 100.0:
        return 'inf'
    else:
        qscore = -10.0 * math.log10((100.0 - percent_identity) / 100.0)
        return f'{qscore:.2f}'


def get_worst_window_identity(expanded_cigar, window_size):
    worst_window_identity = 100.0
    worst_window_location = 0
    for i in range(0, len(expanded_cigar) - window_size):
        cigar_slice = expanded_cigar[i:i+window_size]
        window_identity = 100.0 * cigar_slice.count('=') / window_size
        if window_identity < worst_window_identity:
            worst_window_identity = window_identity
            worst_window_location = i + (window_size // 2)
    return worst_window_identity, worst_window_location


def get_expanded_cigar(cigar):
    expanded_cigar = []
    cigar_parts = re.findall(r'\d+[IDX=]', cigar)
    for p in cigar_parts:
        size = int(p[:-1])
        letter = p[-1]
        expanded_cigar.append(letter * size)
    return ''.join(expanded_cigar)


def get_compression_type(filename):
    """
    Attempts to guess the compression (if any) on a file using the first few bytes.
    http://stackoverflow.com/questions/13044562
    """
    magic_dict = {'gz': (b'\x1f', b'\x8b', b'\x08'),
                  'bz2': (b'\x42', b'\x5a', b'\x68'),
                  'zip': (b'\x50', b'\x4b', b'\x03', b'\x04')}
    max_len = max(len(x) for x in magic_dict)
    unknown_file = open(filename, 'rb')
    file_start = unknown_file.read(max_len)
    unknown_file.close()
    compression_type = 'plain'
    for file_type, magic_bytes in magic_dict.items():
        if file_start.startswith(magic_bytes):
            compression_type = file_type
    if compression_type == 'bz2':
        sys.exit('Error: cannot use bzip2 format - use gzip instead')
    if compression_type == 'zip':
        sys.exit('Error: cannot use zip format - use gzip instead')
    return compression_type


def get_open_func(filename):
    if get_compression_type(filename) == 'gz':
        return gzip.open
    else:  # plain text
        return open


def load_fasta(filename):
    try:
        fasta_seqs = []
        with get_open_func(filename)(filename, 'rt') as fasta_file:
            name = ''
            sequence = ''
            for line in fasta_file:
                line = line.strip()
                if not line:
                    continue
                if line[0] == '>':  # header line = start of new contig
                    if name:
                        fasta_seqs.append(sequence)
                        sequence = ''
                    name = line[1:]
                else:
                    sequence += line
            if name:
                fasta_seqs.append(sequence)
        return fasta_seqs
    except FileNotFoundError:
        return []


def is_indel_homopolymer(i, indel_size, seq_a, seq_b):
    """
    Checks to see if the indel in question is a homopolymer. In this function, the deletion can be
    on either of the two sequences.
    """
    if seq_a[i] == '-':
        for j in range(i, i+indel_size):
            assert seq_a[i] == '-'
            assert seq_b[i] != '-'
            return is_indel_homopolymer_2(i, indel_size, seq_a, seq_b)
    elif seq_b[i] == '-':
        for j in range(i, i+indel_size):
            assert seq_a[i] != '-'
            assert seq_b[i] == '-'
            return is_indel_homopolymer_2(i, indel_size, seq_b, seq_a)
    else:
        assert False


def is_indel_homopolymer_2(i, indel_size, seq_a, seq_b):
    """
    Checks to see if the indel in question is a homopolymer. In this function, the deletion is on
    sequence A.
    """
    bases = []
    for j in range(i, i+indel_size):
        assert seq_a[j] == '-'
        assert seq_b[j] != '-'
        bases.append(seq_b[j])

    # If there are multiple different bases in this indel, it can't be a homopolymer.
    if len(set(bases)) > 1:
        return False

    base = bases[0]
    assert all(b == base for b in bases)

    try:
        if seq_b[i-1] == base and seq_b[i-2] == base and seq_b[i-3] == base:
            return True
        j = i + indel_size - 1
        if seq_b[j+1] == base and seq_b[j+2] == base and seq_b[j+3] == base:
            return True
    except IndexError:
        pass

    return False


if __name__ == '__main__':
    main()
