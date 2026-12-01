# Text Tally

Text Tally counts lines, words, and characters in a UTF-8 text file or piped input. It runs on Python 3.9+ with no dependencies.

```sh
python text_tally.py notes.txt
python text_tally.py notes.txt --json
echo hello world | python text_tally.py
```

Lines include the final line even if it has no line break. Words are separated by whitespace. The character count includes spaces and line endings and counts Unicode code points. An optional UTF-8 byte order mark is ignored.
