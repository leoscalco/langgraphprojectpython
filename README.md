# Langraph Project Python

This is a Python project that uses `langgraph` and `langfuse` to build language agent-based applications.

## Setup

1.  **Install Poetry**: If you don't have Poetry installed, follow the instructions on the [official website](https://python-poetry.org/docs/#installation).

2.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd LangraphProjectPython
    ```

3.  **Install dependencies**:
    ```bash
    poetry install
    ```

4.  **Set up environment variables**:
    -   Create a `.env` file by copying the `.env.example` file:
        ```bash
        cp .env.example .env
        ```
    -   Open the `.env` file and add your API keys for OpenAI and Langfuse.

5.  **Activate the virtual environment**:
    ```bash
    poetry shell
    ```

## Usage

To run the main application, execute the following command:

```bash
python -m langraph_project_python.main
```

## Running Tests

To run the test suite, use the following command:

```bash
poetry run pytest
```

## Linting and Type Checking

This project uses `ruff` for linting and `pyright` for static type checking.

-   **Linting**:
    ```bash
    poetry run ruff check .
    ```

-   **Type Checking**:
    ```bash
    poetry run pyright
    ```
