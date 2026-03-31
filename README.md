# LogStacker

LogStacker is a CLI utility that aggregates log files from various subdirectories into a single, chronological audit trail. Users can specify a target root folder, and the tool recursively scans for files matching specific extensions (like .log or .txt), parses the timestamps using customizable regex patterns, and merges them into a clean, searchable unified file. It includes a filter mode to prune lines containing specific keywords (like 'ERROR' or 'DEBUG') and a 'tail-follow' simulation mode to watch multiple files simultaneously, making it an essential companion for developers who need to debug fragmented application logs spread across complex project structures without needing heavy log-aggregation software.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd logstacker
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start LogStacker.

## Project Structure

```
├── cli.py
├── scanner.py
├── parser.py
├── processor.py
├── utils.py
├── requirements.txt
└── README.md
```

## Modules

- **interface**: Core module for interface functionality.
- **core**: Core module for core functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
