# from moviepy.editor import *

# # Load the mp4 file
# video = VideoFileClip("./downloads/Lofi/1 - Bedtime Lofi 💤  8 hours of relaxing beats to sleep to.mp4")

# # Extract audio from video
# video.audio.write_audiofile("../Songs/8 hours of relaxing beats to sleep to.mp3")

import os

from moviepy.editor import VideoFileClip


def convert_mp4_to_mp3_in_folder(input_folder, output_folder=None):
    """
    Converts all MP4 files in a specified folder to MP3 format.

    Args:
        input_folder (str): The path to the folder containing MP4 files.
        output_folder (str, optional): The path to the folder where MP3 files
                                       will be saved. If None, MP3s are saved
                                       in the input_folder. Defaults to None.
    """
    if not os.path.exists(input_folder):
        print(f"Error: Input folder '{input_folder}' does not exist.")
        return

    if output_folder and not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: '{output_folder}'")

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(".mp4"):
            mp4_filepath = os.path.join(input_folder, filename)

            # Construct output MP3 filename
            base_filename = os.path.splitext(filename)[0]
            if output_folder:
                mp3_filepath = os.path.join(output_folder, f"{base_filename}.mp3")
            else:
                mp3_filepath = os.path.join(input_folder, f"{base_filename}.mp3")

            try:
                video_clip = VideoFileClip(mp4_filepath)
                audio_clip = video_clip.audio
                audio_clip.write_audiofile(mp3_filepath)
                audio_clip.close()
                video_clip.close()
                print(f"Converted '{filename}' to '{os.path.basename(mp3_filepath)}'")
            except Exception as e:
                print(f"Error converting '{filename}': {e}")


input_folder = input("Enter Input Folder")

output_folder = "./downloads/mp3-files"

convert_mp4_to_mp3_in_folder(input_folder, output_folder)
