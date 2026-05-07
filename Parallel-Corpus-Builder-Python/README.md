# Parallel Corpus Builder for English-Dzongkha Machine Translation

This is a beginner-friendly Python Flask web app for building a small English-Dzongkha parallel corpus for machine translation. It stores sentence pairs in `corpus.csv` using UTF-8 encoding, so Dzongkha text can be saved correctly.

The app supports only two translation directions:

- English to Dzongkha
- Dzongkha to English

## Features

- Add English and Dzongkha sentence pairs.
- Save all sentence pairs in `corpus.csv`.
- View saved pairs in a table.
- Search sentence pairs by English or Dzongkha text.
- Filter by translation direction.
- Download/export `corpus.csv`.
- Delete sentence pairs.
- Show success and error messages.
- Validate empty fields before saving.

## Project Structure

```text
Parallel-Corpus-Builder-Python/
  app.py
  corpus.csv
  requirements.txt
  README.md
  templates/
    index.html
  static/
    style.css
```

## Installation

Open PowerShell inside the `Parallel-Corpus-Builder-Python` folder and run:

```powershell
pip install -r requirements.txt
```

## Run The App

```powershell
python app.py
```

## Local URL

Open this URL in your browser:

```text
http://127.0.0.1:5000
```
