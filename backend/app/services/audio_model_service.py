from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import librosa


# -------------------------
# 1. CNNAudioModel (same as notebook)
# -------------------------

class CNNAudioModel(nn.Module):
    """CNN model for audio deepfake detection on MFCC spectrograms"""
    def __init__(self, num_classes: int = 2, dropout: float = 0.5):
        super(CNNAudioModel, self).__init__()

        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Dropout2d(0.2),

            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Dropout2d(0.2),

            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Dropout2d(0.3),

            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((4, 4)),
        )

        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(256 * 4 * 4, 256),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(128, num_classes),
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x


# -------------------------
# 2. Global model load
# -------------------------

BASE_DIR = Path(__file__).resolve().parent.parent.parent
MODEL_PATH = BASE_DIR / "ai_ml_models" / "audio_model_balanced.pth"

DEVICE = torch.device("cpu")

model = CNNAudioModel(num_classes=2, dropout=0.5).to(DEVICE)

state = torch.load(str(MODEL_PATH), map_location=DEVICE)
# Agar checkpoint dict me "state_dict" key ho to handle karne ke liye:
if isinstance(state, dict) and "state_dict" in state:
    state = state["state_dict"]

model.load_state_dict(state, strict=True)
model.eval()


# -------------------------
# 3. Audio preprocessing (MFCC, same config)
# -------------------------

SAMPLE_RATE = 16000
N_MFCC = 40
N_FFT = 512
HOP_LENGTH = 160
DURATION = 4.0
TARGET_LEN = int(SAMPLE_RATE * DURATION)


def preprocess_audio(file_path: str) -> torch.Tensor:
    """
    Notebook ki tarah hi MFCC banata hai:
    - mono
    - 16kHz
    - 4 second pad/trim
    - 40 MFCC
    - standard normalization
    """
    y, sr = librosa.load(file_path, sr=SAMPLE_RATE, mono=True)

    if len(y) > TARGET_LEN:
        y = y[:TARGET_LEN]
    else:
        y = np.pad(y, (0, TARGET_LEN - len(y)))

    mfcc = librosa.feature.mfcc(
        y=y,
        sr=SAMPLE_RATE,
        n_mfcc=N_MFCC,
        n_fft=N_FFT,
        hop_length=HOP_LENGTH,
    )

    mfcc = (mfcc - mfcc.mean()) / (mfcc.std() + 1e-8)

    tensor = torch.tensor(mfcc, dtype=torch.float32).unsqueeze(0).unsqueeze(0)
    return tensor


# -------------------------
# 4. Predict function
# -------------------------

def predict_audio(file_path: str):
    """
    Returns:
        label: "real" (bonafide) / "fake" (spoof)
        confidence: percentage (0–100)
    """
    x = preprocess_audio(file_path).to(DEVICE)

    with torch.no_grad():
        logits = model(x)
        probs = torch.softmax(logits, dim=1).cpu().numpy()[0]

    # Notebook me label 0 = bonafide, 1 = spoof tha
    prob_real = float(probs[0])
    prob_fake = float(probs[1])

    if prob_fake >= 0.5:
        label = "fake"
        confidence = round(prob_fake * 100, 2)
    else:
        label = "real"
        confidence = round(prob_real * 100, 2)

    return label, confidence
