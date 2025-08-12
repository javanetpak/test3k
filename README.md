# Text-to-X Converter

This is a simple web application that provides the following functionalities:

*   **Text-to-Speech (gTTS):** Converts text to speech using Google's Text-to-Speech API.
*   **Text-to-Image:** Converts text to an image.
*   **Text-to-Voice (espeak):** Converts text to speech using the eSpeak NG text-to-speech synthesizer.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Install the dependencies:**
    Make sure you have Python and pip installed. Then, run the following command to install the necessary libraries:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Install eSpeak:**
    This application uses `espeak` for one of the text-to-speech features. You can install it on Debian/Ubuntu with the following command:
    ```bash
    sudo apt-get update && sudo apt-get install -y espeak
    ```

## Running the Application

To run the application, execute the following command:

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`.