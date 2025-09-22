# PDF Corruptor

A simple command-line tool to create corrupted copies of PDF files for testing error handling and recovery mechanisms.

This tool helps QA engineers and developers simulate corrupted PDFs for testing frontend and backend file handling.

## Features

- Three corruption modes:
  - **Truncate**: Keep only the first N bytes of the file
  - **Flip**: Randomly change N bytes throughout the file
  - **Insert**: Insert N random bytes at random positions

## Usage

```bash
python pdf_corruptor.py input.pdf output.pdf [options]
```

### Options

- `--mode {truncate,flip,insert}`: Type of corruption to perform (default: truncate)
- `--n INT`: Number of bytes to corrupt (default: 1024 for truncate, 10 for flip, 50 for insert)
- `--seed INT`: Optional seed for the random number generator

### Examples

Truncate a PDF to the first 2048 bytes:

```bash
python pdf_corruptor.py original.pdf corrupted.pdf --mode truncate --n 2048
```

Flip 20 random bytes:

```bash
python pdf_corruptor.py original.pdf corrupted.pdf --mode flip --n 20
```

Insert 100 random bytes:

```bash
python pdf_corruptor.py original.pdf corrupted.pdf --mode insert --n 100
```

Use a specific random seed for reproducible results:

```bash
python pdf_corruptor.py original.pdf corrupted.pdf --mode flip --n 15 --seed 42
```

## Safety Features

- Prevents accidental overwriting of the input file without confirmation
- Validates parameters to avoid creating empty files

## Notes

- Use only on dummy/test PDFs. Do **not** use on sensitive or production files.
- The script may overwrite files if input and output paths are the same — always double-check paths.
