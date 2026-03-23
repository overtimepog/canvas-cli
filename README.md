# canvas-cli

A CLI tool for downloading and organizing course content from Canvas LMS. Manifest-backed so repeat runs are near-instant — only new or updated files get downloaded.

## Features

- **Manifest tracking** — tracks every downloaded file by Canvas ID + timestamp. Repeat runs skip everything that's already current.
- **Folder-aware** — downloads files from both Canvas modules and course file folders (catches content not linked in modules).
- **Auto PDF conversion** — converts all non-NotebookLM-compatible formats (`.pptx`, `.ppt`, `.xlsx`, `.xls`, `.doc`, etc.) to PDF via LibreOffice.
- **Smart classification** — organizes files into `Lectures/`, `Readings/`, `Briefs/`, `Assignments/`, and `Other/` based on module context and file type.
- **Format subfolders** — originals go into format-specific subfolders (e.g. `Lectures/pptx/`), converted PDFs go into `Lectures/pdf/`.
- **Multi-course** — register multiple courses and download them all with one command.
- **Video skip** — skips large video files by default (override with `--include-videos`).

## Requirements

- Python 3.7+
- `requests` library (`pip install requests`)
- [LibreOffice](https://www.libreoffice.org/) (for PDF conversion, optional but recommended)
  - macOS: `brew install --cask libreoffice`

## Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/canvas-cli.git
cd canvas-cli

# Make the CLI executable
chmod +x canvas

# Configure your Canvas instance
./canvas setup
```

You'll need a Canvas API token. Generate one at:
`https://your-canvas-instance.instructure.com/profile/settings` → **+ New Access Token**

## Usage

### Register a course

```bash
# From the Canvas course URL, grab the course ID (the number after /courses/)
# e.g. https://psu.instructure.com/courses/2436215 → course ID is 2436215

./canvas add eti301 2436215 ~/Documents/ETI-301
./canvas add hcdd264 2443209 ~/Documents/HCDD-264
```

### Download course content

```bash
# Download everything for a course (skips existing files)
./canvas download eti301

# Force re-download (clears manifest)
./canvas download eti301 --force

# Skip PDF conversion
./canvas download eti301 --no-pdf

# Include video files (skipped by default)
./canvas download eti301 --include-videos

# Download all registered courses
./canvas download-all
```

### Browse course content

```bash
# List modules and folders
./canvas ls eti301

# List Canvas folders with file details
./canvas folders eti301 -v

# Show download status
./canvas status eti301

# List all registered courses
./canvas courses
```

## File Organization

Downloaded files are organized into:

```
course-directory/
├── Lectures/
│   ├── pptx/          # Original PowerPoint files
│   └── pdf/           # Converted PDFs
├── Readings/          # PDFs, readings, context narratives
├── Briefs/            # Course briefs
├── Assignments/       # Labs, assignments, worksheets
└── Other/
    ├── Pages/         # Canvas wiki pages saved as HTML
    └── ...            # Data files, accessible versions, etc.
```

## Configuration

Config is stored at `~/.canvas-cli/config.json`. You can also use environment variables:

- `CANVAS_TOKEN` — API token
- `CANVAS_URL` — Base URL (e.g. `https://psu.instructure.com`)

## How It Works

1. Fetches all modules and their items via the Canvas API
2. Downloads `File`, `Page`, and `ExternalUrl` items, classifying each by type
3. Scans all course folders for files not linked in any module
4. Converts non-native formats to PDF using LibreOffice
5. Records everything in `.canvas_manifest.json` so future runs skip known files

The manifest tracks Canvas file IDs and `updated_at` timestamps. If a file is updated on Canvas, it will be re-downloaded on the next run.

## License

MIT
