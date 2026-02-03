# Internship Notification System

This is a simple Python application that matches your resume against mock internship job postings and notifies you of high matches.

## Prerequisites

- Python 3.8+
- pip (Python package installer)

## Setup & Running

1.  **Clone/Download** the repository.
2.  **Navigate** to the project directory:
    ```bash
    cd d:/siva/chatbot
    ```
3.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv .venv
    ```
4.  **Activate the virtual environment**:
    -   **Windows**:
        ```powershell
        .\.venv\Scripts\Activate
        ```
    -   **Mac/Linux**:
        ```bash
        source .venv/bin/activate
        ```
5.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
6.  **Run the Application**:
    ```bash
    python main.py
    ```

## Configuration

-   The application expects a `resume.txt` file in the root directory.
-   Email credentials are currently mocked in `main.py` for demonstration purposes.
