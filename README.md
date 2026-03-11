# AI Vehicle Inspection Assistant

An AI-powered web application built with Streamlit and Google's Gemini generative AI model to automatically inspect vehicle images, detect damages, suggest possible causes, and recommend repair actions and spare parts.

## Features

- **Upload Vehicle Images**: Easily upload images of vehicles in various formats (JPG, JPEG, PNG, WEBP).
- **Automated Damage Detection**: Utilizes the `gemini-2.5-flash` model to analyze the image and identify visible damages.
- **Detailed Inspection Reports**: Generates a comprehensive report including:
  - Detected Issues
  - Possible Causes
  - Recommended Spare Parts
  - Recommended Actions
  - Confidence Level
- **Downloadable Reports**: Save the generated inspection report directly to your device as a text file.

## Prerequisites

Before running the application, make sure you have the following installed:
- Python 3.8+

## Setup Instructions

1. **Install Dependencies**:
   Install the required Python packages using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Google API Key**:
   Ensure you have a `.env` file in the root directory that contains your Google Gemini API key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

## Running the Application

To start the Streamlit application, run the following command in your terminal:

```bash
streamlit run app.py
```

The application will launch and open automatically in your default internet browser (usually at `http://localhost:8501`).

## Tech Stack

- **[Streamlit](https://streamlit.io/)**: For the interactive web interface.
- **[Google Generative AI](https://ai.google.dev/)**: For the Gemini vision model (`gemini-2.5-flash`).
- **[Pillow (PIL)](https://python-pillow.org/)**: For image loading and processing.
- **[python-dotenv](https://saurabh-kumar.com/python-dotenv/)**: For managing environment variables securely.
