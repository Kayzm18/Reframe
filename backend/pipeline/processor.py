"""
Video processor module for handling video processing operations.
"""

import cv2
import numpy as np
from typing import Optional, List, Dict, Any
from pathlib import Path


class VideoProcessor:
    """
    Main video processor class for handling video operations.
    """
    
    def __init__(self, video_path: Optional[str] = None):
        """
        Initialize the video processor.
        
        Args:
            video_path: Path to the video file to process
        """
        self.video_path = video_path
        self.video_capture: Optional[cv2.VideoCapture] = None
        self.metadata: Dict[str, Any] = {}
        
    def load_video(self, video_path: str) -> bool:
        """
        Load a video file for processing.
        
        Args:
            video_path: Path to the video file
            
        Returns:
            True if video loaded successfully, False otherwise
        """
        self.video_path = video_path
        self.video_capture = cv2.VideoCapture(video_path)
        
        if not self.video_capture.isOpened():
            return False
            
        # Extract metadata
        self.metadata = {
            "fps": self.video_capture.get(cv2.CAP_PROP_FPS),
            "frame_count": int(self.video_capture.get(cv2.CAP_PROP_FRAME_COUNT)),
            "width": int(self.video_capture.get(cv2.CAP_PROP_FRAME_WIDTH)),
            "height": int(self.video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        }
        
        return True
    
    def extract_frames(self, interval: int = 1) -> List[np.ndarray]:
        """
        Extract frames from the video at specified intervals.
        
        Args:
            interval: Extract every nth frame (default: 1 for all frames)
            
        Returns:
            List of extracted frames as numpy arrays
        """
        if not self.video_capture:
            raise ValueError("No video loaded. Call load_video() first.")
        
        frames = []
        frame_count = 0
        
        while True:
            ret, frame = self.video_capture.read()
            if not ret:
                break
                
            if frame_count % interval == 0:
                frames.append(frame)
                
            frame_count += 1
        
        # Reset video capture to beginning
        self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
        
        return frames
    
    def get_metadata(self) -> Dict[str, Any]:
        """
        Get video metadata.
        
        Returns:
            Dictionary containing video metadata
        """
        return self.metadata
    
    def release(self):
        """Release video capture resources."""
        if self.video_capture:
            self.video_capture.release()
            self.video_capture = None
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.release()

# Made with Bob
