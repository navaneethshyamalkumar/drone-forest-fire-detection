import cv2
import numpy as np

def preprocess_drone_frame(frame, target_size=(224, 224)):
    """Preprocesses a single frame from drone video feed."""
    # Convert BGR to RGB
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Resize
    resized = cv2.resize(frame_rgb, target_size)
    
    # Normalize to [0, 1]
    normalized = resized.astype(np.float32) / 255.0
    
    return normalized

if __name__ == "__main__":
    dummy_frame = np.zeros((1080, 1920, 3), dtype=np.uint8)
    processed = preprocess_drone_frame(dummy_frame)
    print(f"Processed frame shape: {processed.shape}")
