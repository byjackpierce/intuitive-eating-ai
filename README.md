# Intuitive Eating AI

An AI-powered tool that helps users develop better eating habits through voice notes and personalized insights.

## Core Features

- **Voice Note Input**: Users record voice notes about what they ate and how they feel
- **Fully Dynamic Data Extraction**: AI automatically identifies and creates columns from voice content with no predefined schema
- **Dual Storage**: Raw transcripts + structured data in dynamic columns
- **Immediate AI Response**: AI responds to each voice note with personalized guidance
- **RAG-Powered Guidance**: AI uses evolutionary nutrition documents for personalized advice
- **Time Series Analysis**: Track eating patterns and emotional responses over time

## Technical Stack

- **Frontend**: Simple, clean web app with voice recording (minimal UI for clarity)
- **Backend**: API for voice processing and data storage
- **Database**: Fully dynamic schema with raw transcripts + AI-generated columns
- **AI**: Voice-to-text + dynamic feature extraction + RAG for nutrition guidance
- **Framework**: Evolutionary nutrition principles via document retrieval

## Data Flow

1. Voice note → 2. Text processing → 3. Dynamic column extraction → 4. Store raw + structured → 5. Immediate AI response with insights

## Development Phase 1: Frontend Voice Recording

- Simple HTML/CSS/JS interface
- Voice recording capability
- Display recorded audio and transcript
- Clean, minimal UI for backend development clarity

