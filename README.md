# AI Socrates Learning System

A machine learning-based Socratic tutoring system using GPT-2 for philosophy and self-learning prompts.

## Features

- User authentication (login/register)
- Real-time chat with AI Socrates
- Socratic method: Stimulates critical thinking through questions
- GPU acceleration with CUDA (if available)

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/alok-48/ai-socrates.git
   cd ai-socrates
   ```

2. Create and activate virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the application:
   ```
   python backend/app.py
   ```

5. Open browser to `http://localhost:5000`

## Technologies

- Backend: Flask, Flask-SocketIO
- Frontend: HTML, JavaScript, Socket.IO
- ML: GPT-2 via Transformers, Pickle for serialization
- GPU: CUDA support via PyTorch

## Notes

- Model is saved/loaded using Pickle as per requirements.
- For fine-tuning, prepare data in `data/` and implement in `models.py`.
- Default user: username `user`, password `pass`