from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import json
import os
from datetime import datetime
import uuid

app = Flask(__name__)
CORS(app)  # Allow frontend to communicate with backend

# Database setup
def init_db():
    conn = sqlite3.connect('intuitive_eating.db')
    cursor = conn.cursor()
    
    # Main table for voice notes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS voice_notes (
            id TEXT PRIMARY KEY,
            timestamp TEXT NOT NULL,
            raw_transcript TEXT,
            audio_file_path TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Dynamic columns table to track what data we extract
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS dynamic_columns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            column_name TEXT UNIQUE NOT NULL,
            data_type TEXT DEFAULT 'text',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Extracted data table (key-value pairs)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS extracted_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            voice_note_id TEXT,
            column_name TEXT,
            value TEXT,
            FOREIGN KEY (voice_note_id) REFERENCES voice_notes (id)
        )
    ''')
    
    conn.commit()
    conn.close()

@app.route('/api/voice-note', methods=['POST'])
def process_voice_note():
    try:
        # Get transcript and audio from request
        data = request.get_json()
        if not data or 'transcript' not in data:
            return jsonify({'error': 'No transcript provided'}), 400
        
        raw_transcript = data['transcript']
        
        # Generate unique ID for this voice note
        note_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()
        
        # Save audio file if provided (for now, we'll skip audio files to simplify)
        audio_path = None
        
        # Store in database
        conn = sqlite3.connect('intuitive_eating.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO voice_notes (id, timestamp, raw_transcript, audio_file_path)
            VALUES (?, ?, ?, ?)
        ''', (note_id, timestamp, raw_transcript, audio_path))
        
        # TODO: Extract structured data and create dynamic columns
        # For now, just store basic info
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'note_id': note_id,
            'transcript': raw_transcript,
            'message': 'Voice note processed successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/voice-notes', methods=['GET'])
def get_voice_notes():
    try:
        conn = sqlite3.connect('intuitive_eating.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, timestamp, raw_transcript, created_at 
            FROM voice_notes 
            ORDER BY created_at DESC
        ''')
        
        notes = []
        for row in cursor.fetchall():
            notes.append({
                'id': row[0],
                'timestamp': row[1],
                'transcript': row[2],
                'created_at': row[3]
            })
        
        conn.close()
        
        return jsonify({'notes': notes})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/dynamic-columns', methods=['GET'])
def get_dynamic_columns():
    try:
        conn = sqlite3.connect('intuitive_eating.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM dynamic_columns ORDER BY created_at DESC')
        
        columns = []
        for row in cursor.fetchall():
            columns.append({
                'id': row[0],
                'column_name': row[1],
                'data_type': row[2],
                'created_at': row[3]
            })
        
        conn.close()
        
        return jsonify({'columns': columns})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/extracted-data', methods=['GET'])
def get_extracted_data():
    try:
        conn = sqlite3.connect('intuitive_eating.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM extracted_data ORDER BY id DESC')
        
        data = []
        for row in cursor.fetchall():
            data.append({
                'id': row[0],
                'voice_note_id': row[1],
                'column_name': row[2],
                'value': row[3]
            })
        
        conn.close()
        
        return jsonify({'data': data})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_db()
    print("Database initialized!")
    print("Starting Flask server on http://localhost:5001")
    app.run(debug=True, port=5001)
