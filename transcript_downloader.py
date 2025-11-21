#!/usr/bin/env python3
"""
AI Agents YouTube Transcript Downloader and Metadata Generator
Downloads transcripts from YouTube videos and creates metadata analysis
"""

import subprocess
import json
import os
import csv
import re
from pathlib import Path
from datetime import datetime

class YouTubeTranscriptDownloader:
    def __init__(self, output_dir="transcripts"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.metadata = []

    def sanitize_filename(self, filename):
        """Remove invalid characters from filename"""
        return re.sub(r'[<>:"/\\|?*]', '', filename)

    def download_transcript(self, video_url):
        """Download transcript for a single video"""
        print(f"\n{'='*80}")
        print(f"Processing: {video_url}")
        print(f"{'='*80}\n")

        try:
            # Get video metadata
            metadata_cmd = [
                'yt-dlp',
                '--dump-json',
                '--no-download',
                video_url
            ]

            result = subprocess.run(metadata_cmd, capture_output=True, text=True, check=True)
            video_info = json.loads(result.stdout)

            # Extract metadata
            video_id = video_info.get('id', 'unknown')
            title = video_info.get('title', 'Unknown Title')
            duration = video_info.get('duration', 0)
            view_count = video_info.get('view_count', 0)
            like_count = video_info.get('like_count', 0)
            channel = video_info.get('channel', 'Unknown Channel')
            upload_date = video_info.get('upload_date', 'Unknown')
            description = video_info.get('description', '')

            # Format duration
            duration_mins = duration // 60
            duration_secs = duration % 60
            duration_str = f"{duration_mins}:{duration_secs:02d}"

            # Download transcript
            transcript_filename = self.sanitize_filename(f"{video_id}_{title[:50]}.txt")
            transcript_path = self.output_dir / transcript_filename

            transcript_cmd = [
                'yt-dlp',
                '--write-auto-sub',
                '--write-sub',
                '--sub-lang', 'en',
                '--skip-download',
                '--output', str(transcript_path.with_suffix('')),
                video_url
            ]

            subprocess.run(transcript_cmd, capture_output=True, check=True)

            # Find the downloaded subtitle file
            subtitle_files = list(self.output_dir.glob(f"{video_id}*.*"))
            transcript_content = ""

            for sub_file in subtitle_files:
                if sub_file.suffix in ['.vtt', '.srt']:
                    with open(sub_file, 'r', encoding='utf-8') as f:
                        transcript_content = f.read()
                    # Convert to plain text and save
                    plain_text = self.clean_transcript(transcript_content)
                    with open(transcript_path, 'w', encoding='utf-8') as f:
                        f.write(plain_text)
                    # Remove the subtitle file
                    sub_file.unlink()
                    break

            # Calculate engagement score (views per day since upload)
            if upload_date != 'Unknown':
                try:
                    upload_datetime = datetime.strptime(upload_date, '%Y%m%d')
                    days_since_upload = (datetime.now() - upload_datetime).days
                    if days_since_upload > 0:
                        engagement_score = view_count / days_since_upload
                    else:
                        engagement_score = view_count
                except:
                    engagement_score = 0
            else:
                engagement_score = 0

            # Store metadata
            metadata_entry = {
                'video_id': video_id,
                'title': title,
                'url': video_url,
                'channel': channel,
                'duration': duration_str,
                'views': view_count,
                'likes': like_count,
                'upload_date': upload_date,
                'engagement_score': round(engagement_score, 2),
                'transcript_file': transcript_filename,
                'description': description[:500]  # First 500 chars
            }

            self.metadata.append(metadata_entry)

            print(f"✓ Successfully downloaded transcript for: {title}")
            print(f"  Channel: {channel}")
            print(f"  Duration: {duration_str}")
            print(f"  Views: {view_count:,}")
            print(f"  Engagement Score: {engagement_score:.2f}")

            return metadata_entry

        except subprocess.CalledProcessError as e:
            print(f"✗ Error downloading {video_url}: {e}")
            return None
        except Exception as e:
            print(f"✗ Unexpected error for {video_url}: {e}")
            return None

    def clean_transcript(self, vtt_content):
        """Clean VTT/SRT transcript to plain text"""
        lines = vtt_content.split('\n')
        text_lines = []

        for line in lines:
            # Skip timestamp lines and metadata
            if '-->' in line or line.strip().isdigit() or line.startswith('WEBVTT'):
                continue
            # Skip empty lines
            if not line.strip():
                continue
            text_lines.append(line.strip())

        return ' '.join(text_lines)

    def process_video_list(self, video_list_file):
        """Process all videos from a file"""
        with open(video_list_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]

        print(f"Found {len(urls)} videos to process\n")

        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] Processing video...")
            self.download_transcript(url)

        return self.metadata

    def save_metadata_csv(self, output_file="metadata.csv"):
        """Save metadata to CSV file"""
        if not self.metadata:
            print("No metadata to save")
            return

        csv_path = Path(output_file)

        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            fieldnames = ['video_id', 'title', 'url', 'channel', 'duration', 'views',
                         'likes', 'upload_date', 'engagement_score', 'transcript_file',
                         'description', 'usefulness_score', 'quality_score', 'summary', 'tags']

            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            for entry in self.metadata:
                # Add placeholder scores and summary (to be filled by analysis)
                entry['usefulness_score'] = 'TBD'
                entry['quality_score'] = 'TBD'
                entry['summary'] = 'To be analyzed'
                entry['tags'] = 'AI, Agents, Machine Learning'
                writer.writerow(entry)

        print(f"\n✓ Metadata saved to: {csv_path}")
        print(f"  Total videos processed: {len(self.metadata)}")

if __name__ == "__main__":
    # Initialize downloader
    downloader = YouTubeTranscriptDownloader(output_dir="transcripts")

    # Process video list
    print("Starting YouTube Transcript Downloader...")
    print("="*80)

    video_list_file = "video_list.txt"

    if not os.path.exists(video_list_file):
        print(f"Error: {video_list_file} not found!")
        print("Please create a video_list.txt file with YouTube URLs (one per line)")
        exit(1)

    # Download all transcripts
    metadata = downloader.process_video_list(video_list_file)

    # Save metadata
    downloader.save_metadata_csv("metadata.csv")

    print("\n" + "="*80)
    print("✓ All downloads complete!")
    print("="*80)
