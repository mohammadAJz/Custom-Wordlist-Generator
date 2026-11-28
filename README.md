# Custom Wordlist Generator

**Custom Wordlist Generator v3.0** is a Python-based tool that generates customized wordlists from user-provided keywords.

The project was developed to practice Python programming and explore the development of auxiliary tools for cybersecurity and authorized penetration testing.

## Project Information

| Property | Value |
|---|---|
| Project Name | Custom Wordlist Generator |
| Version | 3.0 |
| Language | Python |
| Main File | `main.py` |
| Tested Environment | Kali Linux |
| Output Directory | `output/` |
| Virtual Environment | `venv/` |

## Features

- Interactive input mode.
- Generate wordlists from custom keywords.
- Support multiple input words using `--words`.
- Configure minimum and maximum output length.
- Specify a custom output file path.
- Support year-based inputs using `--years`.
- Enable or disable duplicate removal.
- Generate additional variations with `--full-variants`.
- Control overwriting existing output files with `--force`.

## Requirements

- Kali Linux or another Linux distribution.
- Python 3.
- Git.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mohammadAJz/Custom-Wordlist-Generator.git
```

### 2. Navigate to the project directory

```bash
cd Custom-Wordlist-Generator
```

### 3. Create a Python virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

After successful activation, `(venv)` should appear at the beginning of your terminal prompt.

## Usage

### Interactive Mode

Run the program:

```bash
python main.py
```

The program starts and allows you to provide input through its interactive interface.

### Command-Line Mode

You can also provide words directly through command-line arguments.

Example:

```bash
python main.py --words TEST LAB --min-len 6 --max-len 12 --output output/test.txt
```

This example uses two test keywords, sets the minimum output length to 6, the maximum length to 12, and saves the generated wordlist to `output/test.txt`.

## Command-Line Options

| Argument | Description |
|---|---|
| `--words` / `-w` | Provide input words |
| `--years` / `-y` | Provide years |
| `--min-len` | Set minimum word length |
| `--max-len` | Set maximum word length |
| `--output` / `-o` | Specify the output file path |
| `--force` | Allow overwriting an existing output file |
| `--no-dedup` | Disable duplicate removal |
| `--full-variants` | Enable additional word variations |

To view all available options:

```bash
python main.py --help
```

## Output Management

Generated wordlists are saved to the specified output path.

The following commands can help you inspect the generated files.

**List output files:**

```bash
ls -lh output/
```

**Display the first 20 lines:**

```bash
head -n 20 output/test.txt
```

**Count the generated lines:**

```bash
wc -l output/test.txt
```

### Overwriting an Existing File

To overwrite an existing output file, use `--force`:

```bash
python main.py --words TEST LAB --min-len 6 --max-len 12 --output output/test.txt --force
```

Use this option carefully because the previous file content may be replaced.

## Output Verification

After generating a wordlist, you can perform basic checks.

**Check for duplicate lines:**

```bash
sort output/test.txt | uniq -d | head -n 20
```

If no output is displayed, no duplicate lines were found by this check.

**Check alphabetical sorting:**

```bash
sort -c output/test.txt
```

If no message is displayed, the file is sorted according to the system's sorting rules.

## Initial Test

The program was initially tested using two sample keywords:

- `TEST`
- `LAB`

Command:

```bash
python main.py --words TEST LAB --min-len 6 --max-len 12 --output output/test.txt
```

Test result:

```text
[+] Generating wordlist...

[+] Wordlist generated successfully!
[+] Total lines: 2422
[+] Output file: output/test.txt
```

This initial test confirmed that the program could:

- Accept input keywords.
- Execute the generation process.
- Create an output file.
- Report the number of generated lines.

**Note:** This initial test does not constitute complete verification of the generation algorithm, duplicate handling, or error handling.

## Running the Project Again

Whenever you open a new terminal, navigate to the project directory and activate the virtual environment:

```bash
cd ~/CustomWordlist
source venv/bin/activate
python main.py
```

When you finish working, deactivate the virtual environment:

```bash
deactivate
```

## Security Notice

This tool is intended for educational purposes, personal labs, CTF challenges, and authorized security assessments.

- Use only fabricated data or information you are authorized to use.
- Do not use this tool against systems without explicit permission.
- Generated wordlists may contain sensitive information. Store and share them carefully.
- Review existing output files before using `--force`.
- Keep output size and generation limits under control.

## Author

**MJ**

GitHub: [mohammadAJz](https://github.com/mohammadAJz)

## License

No license has currently been specified for this project.