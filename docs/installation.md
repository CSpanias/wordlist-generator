# Installation

## UV (Recommended)

> Recommended for most users who simply want to use the tool.

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install wordlist-generator
uv tool install git+https://github.com/CSpanias/wordlist-generator

# Verify installation
wordlist-generator -h

# Update
uv tool upgrade wordlist-generator
```

## Development Installation

> Recommended for contributors and anyone modifying the source code.
>
> The editable installation (`-e`) allows local code changes to take effect immediately without reinstalling the package.

```bash
# Clone repository
git clone https://github.com/CSpanias/wordlist-generator
cd wordlist-generator

# Create virtual environment
uv venv

# Install editable package
uv pip install -e .

# Verify installation
wordlist-generator -h

# Install test dependencies and run the test suite
uv pip install "pytest>=9,<10"
python -m pytest tests
```
