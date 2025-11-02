# Quick Test Guide - Persistence Features

## ✅ Test 1: Document Upload Persistence

1. **Open Application**: http://localhost:3000
2. **Go to Upload tab**
3. **Upload any file** (PDF, TXT, DOCX, image, or audio)
4. **Wait for "completed" status**
5. **Press F5 to refresh the page**
6. **Check Upload tab**
   - ✅ Document should still be there!
   - ✅ Document count should match!

## ✅ Test 2: Tab Switching

1. **Upload a document** (if not already done)
2. **Note the document count**
3. **Switch to Query tab**
4. **Switch to Settings tab**
5. **Switch back to Upload tab**
   - ✅ Document count should be the same!
   - ✅ Documents should still be listed!

## ✅ Test 3: API Key Persistence

1. **Go to Settings tab**
2. **Find API Key Configuration section**
3. **Enter API key for any provider**:
   - OpenAI: `sk-test123...`
   - Gemini: `AIza...`
   - Anthropic: `sk-ant-...`
4. **Click Save**
5. **Press F5 to refresh page**
6. **Go back to Settings tab**
   - ✅ API key should show as configured!
   - ✅ Key will be masked (e.g., `sk-t...123`)

## ✅ Test 4: Server Restart

1. **Upload some documents**
2. **Save API keys in Settings**
3. **Close both PowerShell windows** (Backend and Frontend)
4. **Restart servers**:
   ```powershell
   # In Backend folder
   python run_server.py
   
   # In frontend folder (new terminal)
   npm run dev
   ```
5. **Open http://localhost:3000**
   - ✅ All documents should be restored!
   - ✅ API keys should be loaded!

## ✅ Test 5: Document Deletion

1. **Go to Upload tab**
2. **Find a document**
3. **Click Delete button**
4. **Confirm deletion**
   - ✅ Document removed from list
   - ✅ Document count decreases
5. **Refresh page**
   - ✅ Document stays deleted!

## API Endpoints (for advanced testing)

### List All Documents
```bash
curl http://localhost:8000/api/v1/documents/list
```

### Get Document by ID
```bash
curl http://localhost:8000/api/v1/documents/{document_id}
```

### Delete Document
```bash
curl -X DELETE http://localhost:8000/api/v1/documents/{document_id}
```

### Get Document Stats
```bash
curl http://localhost:8000/api/v1/documents/stats/summary
```

### Get API Keys Status
```bash
curl http://localhost:8000/api/v1/config/api-keys
```

### Save API Key
```bash
curl -X POST "http://localhost:8000/api/v1/config/api-keys?provider=openai&api_key=sk-..."
```

## Data Storage Locations

### Database
```
parallel_RAG_deep/data/metadata/rag_system.db
```
- Contains: Documents, Chunks, Query Logs
- Format: SQLite
- Can view with: DB Browser for SQLite

### API Keys
```
parallel_RAG_deep/data/api_keys.json
```
- Contains: Provider → API Key mapping
- Format: JSON
- ⚠️ Keep secure! (added to .gitignore)

### Uploaded Files
```
parallel_RAG_deep/uploads/{document_id}_{filename}
```
- Original uploaded files
- Referenced by database

### Vector Indices
```
parallel_RAG_deep/vectors/{document_id}/
```
- FAISS vector indices
- Used for semantic search

## Troubleshooting

### Documents Not Appearing
1. Check backend logs for errors
2. Verify database file exists: `data/metadata/rag_system.db`
3. Test API directly: `curl http://localhost:8000/api/v1/documents/list`
4. Check browser console for frontend errors

### API Keys Not Saving
1. Check file exists: `data/api_keys.json`
2. Verify file permissions (should be writable)
3. Test API: `curl http://localhost:8000/api/v1/config/api-keys`
4. Check backend logs for write errors

### Database Locked Error
1. Close all database browser applications
2. Restart backend server
3. Only one process should access DB at a time

## Success Indicators

You know persistence is working when:
- ✅ Upload tab shows documents after page refresh
- ✅ Document count doesn't reset when switching tabs
- ✅ Settings shows configured providers after refresh
- ✅ Documents survive server restart
- ✅ Database file grows as you upload more documents

## Current Status

Backend: ✅ Running on port 8000
Frontend: ✅ Running on port 3000
Database: ✅ 1 document already stored
Persistence: ✅ Fully functional

**Everything is working!** 🎉
