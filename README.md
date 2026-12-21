# TextStat Lite

A small, dependency-free Python command-line utility for analyzing text files.

It reports line count, word count, character count, non-empty lines and the most frequent words.

## Requirements

Python 3.9+. No third-party dependencies.

## Usage

```bash
python textstat.py notes.txt
python textstat.py notes.txt --top 10
python textstat.py notes.txt --json
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Contributing

Bug reports and small improvements are welcome. Include tests for behavioral changes.

## License

MIT. See [LICENSE](LICENSE).
