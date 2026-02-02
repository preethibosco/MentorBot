# Academic Chatbot - Testing Guide

## 🧪 Complete Testing Guide

**Date**: January 5, 2026
**Servers Required**: Backend (Port 8888), Frontend (Port 3000)

---

## ✅ Pre-Test Checklist

### 1. Start Backend Server
```bash
cd src/backend
uvicorn app.main:app --host 0.0.0.0 --port 8888 --reload
```

**Verify Backend is Running:**
- Open: http://localhost:8888/health
- Should see: `{"status": "healthy"}`
- API Docs: http://localhost:8888/docs

### 2. Start Frontend Server
```bash
cd frontend
npm start
```

**Verify Frontend is Running:**
- Should auto-open: http://localhost:3000
- If not, manually open: http://localhost:3000

---

## 🎯 Test Scenarios

### Test 1: User Creation & Login

#### Steps:
1. Open http://localhost:3000
2. You should see the **User Selector** page with a gradient background
3. Click **"Create New Account"**
4. Fill in:
   - Username: `student1`
   - Email: `student1@example.com`
5. Click **"Create Account"**

**Expected Result:**
- ✅ User created successfully
- ✅ Automatically logged in
- ✅ Redirected to Student Dashboard

---

### Test 2: Student View - Chat Without Documents

#### Steps:
1. After logging in, you should see **"Student Dashboard"**
2. At the top-right, you'll see **"Student View"** and **"Educator View"** buttons
3. Make sure **"Student View"** is selected (blue background)
4. In the chat interface, type: **"What is machine learning?"**
5. Click **"Send"** or press Enter

**Expected Result:**
- ✅ Message appears on the right (blue bubble)
- ✅ Loading indicator shows while processing
- ✅ AI response appears on the left (gray bubble)
- ✅ Response says: "I don't have enough information in my knowledge base..."
- ✅ Message saved to chat history

**Note:** This is expected because no documents have been uploaded yet!

---

### Test 3: Switch to Educator View

#### Steps:
1. Click **"Educator View"** button (top-right corner)
2. You should see the **Educator Dashboard**

**Expected Result:**
- ✅ Two tabs appear: "Document Management" and "Test Chatbot"
- ✅ "Document Management" tab is active by default
- ✅ Shows upload area with drag-and-drop zone

---

### Test 4: Upload Document

#### Steps:
1. In Educator View, on the **"Document Management"** tab
2. Create a test file or use one:

**Option A: Create Test File**
```bash
# In a terminal, create a test file
echo "Machine learning is a subset of artificial intelligence that enables computers to learn from data without being explicitly programmed. Key concepts include supervised learning, unsupervised learning, and reinforcement learning. Popular algorithms are linear regression, decision trees, neural networks, and support vector machines." > ~/test_ml_document.txt
```

**Option B: Use Existing File**
- Use any PDF, DOCX, or TXT file about machine learning or any topic

3. **Upload the file:**
   - **Option 1**: Click the upload area and select the file
   - **Option 2**: Drag and drop the file onto the upload area

**Expected Result:**
- ✅ "Uploading..." indicator appears
- ✅ Success message: "[filename] uploaded successfully!"
- ✅ File appears in the document list below
- ✅ Status shows "pending" → changes to "processing" → becomes "completed"
- ✅ Green badge shows "completed" status

---

### Test 5: Check Document Status

#### Steps:
1. Look at the document list in the Educator View
2. Each document shows:
   - Filename
   - File size
   - Upload date
   - Status badge

**Expected Result:**
- ✅ Document status shows as "completed" (green)
- ✅ File metadata is displayed correctly
- ✅ Processing timestamp is shown

---

### Test 6: Test Chat with Documents (Educator)

#### Steps:
1. Still in **Educator View**
2. Click the **"Test Chatbot"** tab
3. Type a question related to your uploaded document:
   - Example: "What is machine learning?"
   - Or: "Explain supervised learning"
4. Click **"Send"**

**Expected Result:**
- ✅ Question appears on the right (blue bubble)
- ✅ Loading indicator appears
- ✅ AI generates answer based on uploaded document
- ✅ Answer appears on the left (gray bubble)
- ✅ Answer should reference content from your document
- ✅ Response time: 2-4 seconds

---

### Test 7: Student View with Documents

#### Steps:
1. Click **"Student View"** button (top-right)
2. You're now back in Student Dashboard
3. Ask the same question: "What is machine learning?"
4. Click **"Send"**

**Expected Result:**
- ✅ AI now provides an answer based on the uploaded document
- ✅ Answer is relevant and detailed
- ✅ Different from the previous "no information" response

---

### Test 8: Chat History

#### Steps:
1. Scroll up in the chat interface
2. You should see all previous messages

**Expected Result:**
- ✅ All questions and answers are visible
- ✅ Messages are in chronological order
- ✅ Timestamps are displayed
- ✅ User questions on the right (blue)
- ✅ AI answers on the left (gray)

---

### Test 9: Conversation Context

#### Steps:
1. Ask a follow-up question that requires context:
   - First question: "What is machine learning?"
   - Wait for answer
   - Follow-up: "Can you give me examples?"
2. Click **"Send"**

**Expected Result:**
- ✅ AI understands the context (it knows you're asking about ML)
- ✅ Provides relevant examples
- ✅ Uses conversation history for context

---

### Test 10: Upload Multiple Documents

#### Steps:
1. Switch to **Educator View**
2. Go to **"Document Management"** tab
3. Upload 2-3 more files on different topics

**Expected Result:**
- ✅ Each file uploads successfully
- ✅ All files appear in the list
- ✅ Each shows individual status
- ✅ All eventually show "completed" status

---

### Test 11: Delete Document

#### Steps:
1. In **Educator View** → **"Document Management"**
2. Find a document in the list
3. Click the **trash icon** (🗑️) on the right
4. Confirm deletion in the popup

**Expected Result:**
- ✅ Confirmation dialog appears
- ✅ After confirming, success message appears
- ✅ Document removed from the list
- ✅ File count updates

---

### Test 12: Error Handling - Invalid File Type

#### Steps:
1. Try to upload a file with invalid extension (e.g., .exe, .zip)
2. Create a test file:
```bash
echo "test" > ~/test.exe
```
3. Try to upload this file

**Expected Result:**
- ✅ Error message appears
- ✅ Message says: "File type .exe not allowed. Allowed types: ['.pdf', '.docx', '.txt', '.doc']"
- ✅ File is not uploaded
- ✅ Document list unchanged

---

### Test 13: Logout and Re-login

#### Steps:
1. Click **"Logout"** button (top-right corner)
2. You're redirected to User Selector page
3. Select your user from the list
4. Click to login

**Expected Result:**
- ✅ Logged out successfully
- ✅ Can see list of existing users
- ✅ Can select and login
- ✅ Chat history is preserved
- ✅ Documents are still available

---

### Test 14: Create Multiple Users

#### Steps:
1. Logout if logged in
2. Create another user:
   - Username: `educator1`
   - Email: `educator1@example.com`
3. Login as this new user
4. Upload a different document
5. Ask questions

**Expected Result:**
- ✅ New user created
- ✅ Each user has separate chat history
- ✅ Documents are shared across users
- ✅ Can switch between users

---

### Test 15: Mobile Responsiveness

#### Steps:
1. Open browser developer tools (F12)
2. Toggle device toolbar (Ctrl+Shift+M)
3. Select mobile device (iPhone, iPad, etc.)
4. Test the interface

**Expected Result:**
- ✅ Layout adapts to mobile screen
- ✅ All buttons are accessible
- ✅ Chat interface works on mobile
- ✅ Upload works on mobile
- ✅ Navigation is usable

---

## 🔍 Advanced Testing

### Test 16: Large Document Upload

#### Steps:
1. Upload a large PDF file (10-50 MB)
2. Watch the processing status

**Expected Result:**
- ✅ File uploads successfully
- ✅ Processing takes longer but completes
- ✅ Status updates correctly
- ✅ Can query the document content

---

### Test 17: Multiple Concurrent Questions

#### Steps:
1. Ask a question
2. Before the answer arrives, ask another question
3. Watch how the system handles it

**Expected Result:**
- ✅ Each question is processed
- ✅ Answers appear in order
- ✅ No errors occur
- ✅ Loading states work correctly

---

### Test 18: Complex Questions

#### Steps:
1. Ask a complex, multi-part question:
   - "What is machine learning, how does it differ from deep learning, and what are the main applications?"
2. Wait for response

**Expected Result:**
- ✅ AI provides comprehensive answer
- ✅ Addresses all parts of the question
- ✅ Uses information from documents
- ✅ Response is well-structured

---

## 📊 Expected Behavior Summary

### ✅ What Should Work

| Feature | Expected Behavior |
|---------|-------------------|
| User Login | Fast, smooth, no errors |
| Chat Interface | Responsive, real-time updates |
| Document Upload | Progress indication, status tracking |
| AI Responses | 2-4 seconds, contextual answers |
| History | Persistent, chronological |
| Role Switching | Instant, smooth transition |
| Error Messages | Clear, user-friendly |
| Loading States | Visible during async operations |

### ❌ Known Limitations

1. **First Chat Without Documents**: Will return "no information" message
2. **Processing Time**: Large files take longer to process
3. **API Rate Limits**: Gemini API has rate limits
4. **File Size**: Max 100MB per file

---

## 🐛 Troubleshooting

### Issue: Frontend won't load
**Solution:**
```bash
# Check if port 3000 is available
lsof -ti:3000
# Kill process if needed
kill -9 $(lsof -ti:3000)
# Restart
cd frontend && npm start
```

### Issue: Backend not responding
**Solution:**
```bash
# Check if backend is running
curl http://localhost:8888/health
# Restart if needed
cd src/backend
uvicorn app.main:app --port 8888 --reload
```

### Issue: CORS errors
**Solution:** Backend already has CORS configured. Clear browser cache and reload.

### Issue: Chat doesn't respond
**Solution:**
1. Check backend logs
2. Verify GOOGLE_API_KEY is set in .env
3. Check internet connection (for Gemini API)

### Issue: Document upload fails
**Solution:**
1. Check file type (must be .pdf, .docx, .txt, .doc)
2. Check file size (max 100MB)
3. Verify backend is running

---

## 📸 What You Should See

### 1. User Selector Page
- Gradient blue-purple background
- White card in center
- "Academic Chatbot" title
- User list or create form

### 2. Student Dashboard
- White header with "Student Dashboard"
- Role selector (top-right)
- Large chat interface
- Blue send button

### 3. Educator Dashboard
- White header with "Educator Dashboard"
- Two tabs below header
- Document upload area (tab 1)
- Chat interface (tab 2)

### 4. Chat Interface
- User messages: Blue bubbles on right
- AI messages: Gray bubbles on left
- Input box at bottom
- Auto-scroll to latest message

### 5. Document Upload
- Dashed border upload area
- Upload icon
- Document list below
- Status badges (green/yellow/red)

---

## ✅ Test Completion Checklist

- [ ] User creation works
- [ ] User login works
- [ ] Student view loads
- [ ] Educator view loads
- [ ] Role switching works
- [ ] Document upload works
- [ ] Document status updates
- [ ] Chat sends messages
- [ ] AI responds correctly
- [ ] Chat history displays
- [ ] Context is maintained
- [ ] Multiple documents work
- [ ] Document deletion works
- [ ] Error handling works
- [ ] Logout works
- [ ] Mobile responsive

---

## 🎯 Success Criteria

**The application is working correctly if:**

1. ✅ You can create and login as a user
2. ✅ You can upload documents and they process successfully
3. ✅ You can ask questions and receive AI-generated answers
4. ✅ Chat history is preserved
5. ✅ You can switch between Student and Educator views
6. ✅ All UI elements are responsive and styled correctly
7. ✅ Errors are handled gracefully with clear messages

---

## 📞 Need Help?

If you encounter issues:
1. Check the browser console for errors (F12)
2. Check backend logs in the terminal
3. Verify both servers are running
4. Check the API documentation at http://localhost:8888/docs
5. Review the TROUBLESHOOTING section above

---

**Happy Testing! 🚀**
