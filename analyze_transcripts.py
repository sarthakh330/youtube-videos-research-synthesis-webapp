#!/usr/bin/env python3
"""
AI Agents Transcript Analyzer
Analyzes transcripts for industry trends, challenges, and impact
Generates usefulness/quality scores and comprehensive summaries
"""

import csv
import os
from pathlib import Path
import re
from collections import Counter

class TranscriptAnalyzer:
    def __init__(self, metadata_file="metadata.csv", transcripts_dir="transcripts"):
        self.metadata_file = metadata_file
        self.transcripts_dir = Path(transcripts_dir)
        self.metadata = []

        # Keywords for industry analysis
        self.industry_keywords = {
            'healthcare': ['healthcare', 'medical', 'hospital', 'patient', 'diagnosis', 'clinical'],
            'finance': ['finance', 'banking', 'trading', 'investment', 'fintech', 'payment'],
            'enterprise': ['enterprise', 'b2b', 'saas', 'workflow', 'automation', 'productivity'],
            'customer_service': ['customer service', 'support', 'helpdesk', 'ticket', 'crm'],
            'legal': ['legal', 'law', 'contract', 'compliance', 'regulatory'],
            'education': ['education', 'learning', 'teaching', 'student', 'course'],
            'ecommerce': ['ecommerce', 'retail', 'shopping', 'marketplace', 'commerce'],
            'manufacturing': ['manufacturing', 'supply chain', 'logistics', 'inventory'],
            'coding': ['coding', 'programming', 'developer', 'software', 'code generation', 'github', 'vscode', 'cursor']
        }

        self.challenge_keywords = [
            'challenge', 'problem', 'difficulty', 'limitation', 'constraint',
            'hallucination', 'reliability', 'accuracy', 'trust', 'safety',
            'cost', 'latency', 'performance', 'scalability', 'compute'
        ]

        self.trend_keywords = [
            'agent', 'agentic', 'vertical ai', 'reasoning', 'planning',
            'tool use', 'multimodal', 'autonomous', 'workflow', 'automation',
            'rag', 'retrieval', 'context', 'fine-tuning', 'reinforcement learning'
        ]

    def read_metadata(self):
        """Read existing metadata CSV"""
        with open(self.metadata_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.metadata = list(reader)
        return self.metadata

    def read_transcript(self, filename):
        """Read transcript file"""
        filepath = self.transcripts_dir / filename
        if not filepath.exists():
            return ""

        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()

    def extract_keywords(self, text, keywords):
        """Count keyword occurrences in text"""
        text_lower = text.lower()
        return sum(text_lower.count(keyword) for keyword in keywords)

    def analyze_industry_focus(self, transcript):
        """Determine which industries are discussed"""
        industries = []
        for industry, keywords in self.industry_keywords.items():
            count = self.extract_keywords(transcript, keywords)
            if count > 0:
                industries.append((industry, count))

        # Sort by count and return top 3
        industries.sort(key=lambda x: x[1], reverse=True)
        return [ind[0] for ind in industries[:3]]

    def calculate_usefulness_score(self, transcript, title):
        """Calculate usefulness score (1-10) based on industry relevance"""
        score = 5.0  # Base score

        # Industry applications mentioned (+2 points)
        industries = self.analyze_industry_focus(transcript)
        if len(industries) >= 2:
            score += 2
        elif len(industries) == 1:
            score += 1

        # Challenges discussed (+1.5 points)
        challenge_count = self.extract_keywords(transcript, self.challenge_keywords)
        if challenge_count > 10:
            score += 1.5
        elif challenge_count > 5:
            score += 1

        # Trend coverage (+1.5 points)
        trend_count = self.extract_keywords(transcript, self.trend_keywords)
        if trend_count > 20:
            score += 1.5
        elif trend_count > 10:
            score += 1

        # Length consideration - longer talks often have more depth
        word_count = len(transcript.split())
        if word_count > 15000:
            score += 0.5

        return min(round(score, 1), 10.0)

    def calculate_quality_score(self, transcript, views, engagement_score):
        """Calculate quality score (1-10) based on content and popularity"""
        score = 5.0  # Base score

        # High engagement (+2 points)
        if engagement_score > 5000:
            score += 2
        elif engagement_score > 1000:
            score += 1

        # View count indicator (+1 point)
        if views > 1000000:
            score += 1
        elif views > 500000:
            score += 0.5

        # Content depth - varied vocabulary (+1.5 points)
        words = transcript.lower().split()
        if len(words) > 100:
            unique_ratio = len(set(words)) / len(words)
            if unique_ratio > 0.3:
                score += 1.5
            elif unique_ratio > 0.2:
                score += 1

        # Technical depth (+0.5 points)
        technical_terms = ['transformer', 'attention', 'neural', 'training', 'inference',
                          'parameters', 'tokens', 'embeddings', 'fine-tune']
        tech_count = self.extract_keywords(transcript, technical_terms)
        if tech_count > 10:
            score += 0.5

        return min(round(score, 1), 10.0)

    def generate_summary(self, transcript, title, industries):
        """Generate 2-paragraph summary focusing on key insights"""
        # Extract key sentences (simplified approach)
        sentences = re.split(r'[.!?]+', transcript)
        sentences = [s.strip() for s in sentences if len(s.split()) > 10][:100]

        # Find sentences with key terms
        key_sentences = []

        # Look for industry impact sentences
        for sentence in sentences:
            sentence_lower = sentence.lower()
            if any(keyword in sentence_lower for keyword in ['vertical ai', 'agent', 'industry', 'company', 'startup', 'use case']):
                if len(sentence.split()) > 15 and len(sentence.split()) < 50:
                    key_sentences.append(sentence)
                    if len(key_sentences) >= 3:
                        break

        # Look for challenge sentences
        challenge_sentences = []
        for sentence in sentences:
            sentence_lower = sentence.lower()
            if any(keyword in sentence_lower for keyword in ['challenge', 'problem', 'limitation', 'difficult']):
                if len(sentence.split()) > 15 and len(sentence.split()) < 50:
                    challenge_sentences.append(sentence)
                    if len(challenge_sentences) >= 2:
                        break

        # Construct summary
        para1 = f"This talk explores {title.lower()}, "
        if industries:
            para1 += f"with significant focus on {', '.join(industries)} applications. "

        if key_sentences:
            para1 += key_sentences[0][:200] + "..."
        else:
            para1 += "covering the latest developments in AI agents and their practical implementations across various industries."

        para2 = "Key insights include "
        if challenge_sentences:
            para2 += challenge_sentences[0][:200] + "... "
        else:
            para2 += "discussions on the current state of AI agent technology, deployment challenges, and future opportunities. "

        para2 += "The content provides valuable perspective on real-world AI agent adoption and the evolving landscape of autonomous AI systems."

        return f"{para1}\n\n{para2}"

    def generate_tags(self, transcript, industries):
        """Generate relevant tags based on content"""
        tags = ['AI Agents', 'Industry Trends']

        # Add industry tags
        for industry in industries:
            tags.append(industry.replace('_', ' ').title())

        # Check for specific topics
        transcript_lower = transcript.lower()

        if 'vertical ai' in transcript_lower:
            tags.append('Vertical AI')
        if any(term in transcript_lower for term in ['reasoning', 'planning', 'chain of thought']):
            tags.append('AI Reasoning')
        if 'tool use' in transcript_lower or 'function calling' in transcript_lower:
            tags.append('Tool Use')
        if 'rag' in transcript_lower or 'retrieval' in transcript_lower:
            tags.append('RAG')
        if 'multimodal' in transcript_lower:
            tags.append('Multimodal AI')
        if any(term in transcript_lower for term in ['startup', 'founder', 'company', 'business']):
            tags.append('Startup Insights')
        if 'challenge' in transcript_lower or 'limitation' in transcript_lower:
            tags.append('Challenges')
        if any(term in transcript_lower for term in ['coding', 'programming', 'developer', 'github']):
            tags.append('AI Coding')
        if 'autonomous' in transcript_lower or 'automation' in transcript_lower:
            tags.append('Automation')
        if 'llm' in transcript_lower or 'language model' in transcript_lower:
            tags.append('LLMs')

        return ', '.join(tags[:10])  # Limit to 10 tags

    def analyze_all(self):
        """Analyze all transcripts and update metadata"""
        print("Starting transcript analysis...")
        print("="*80)

        self.read_metadata()

        for i, entry in enumerate(self.metadata, 1):
            print(f"\n[{i}/{len(self.metadata)}] Analyzing: {entry['title']}")

            # Read transcript
            transcript = self.read_transcript(entry['transcript_file'])

            if not transcript:
                print(f"  ⚠ Warning: No transcript found for {entry['transcript_file']}")
                entry['usefulness_score'] = 'N/A'
                entry['quality_score'] = 'N/A'
                entry['summary'] = 'Transcript not available'
                entry['tags'] = 'N/A'
                continue

            # Analyze
            industries = self.analyze_industry_focus(transcript)
            usefulness = self.calculate_usefulness_score(transcript, entry['title'])
            quality = self.calculate_quality_score(
                transcript,
                int(entry['views']),
                float(entry['engagement_score'])
            )
            summary = self.generate_summary(transcript, entry['title'], industries)
            tags = self.generate_tags(transcript, industries)

            # Update entry
            entry['usefulness_score'] = str(usefulness)
            entry['quality_score'] = str(quality)
            entry['summary'] = summary
            entry['tags'] = tags

            print(f"  ✓ Usefulness Score: {usefulness}/10")
            print(f"  ✓ Quality Score: {quality}/10")
            print(f"  ✓ Industries: {', '.join(industries) if industries else 'General'}")
            print(f"  ✓ Tags: {tags}")

        # Save updated metadata
        self.save_metadata()

        print("\n" + "="*80)
        print("✓ Analysis complete!")
        print("="*80)

    def save_metadata(self):
        """Save analyzed metadata to CSV"""
        fieldnames = ['video_id', 'title', 'url', 'channel', 'duration', 'views',
                     'likes', 'upload_date', 'engagement_score', 'transcript_file',
                     'description', 'usefulness_score', 'quality_score', 'summary', 'tags']

        with open(self.metadata_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.metadata)

        print(f"\n✓ Updated metadata saved to: {self.metadata_file}")

if __name__ == "__main__":
    analyzer = TranscriptAnalyzer()
    analyzer.analyze_all()
