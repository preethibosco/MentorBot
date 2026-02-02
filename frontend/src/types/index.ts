export interface User {
  id: number;
  username: string;
  email: string;
}

export interface UserCreate {
  username: string;
  email: string;
}

export interface ChatMessage {
  user_id: number;
  question: string;
  answer: string;
  timestamp: string;
}

export interface ChatRequest {
  message: string;
  user_id: number;
}

export interface ChatResponse {
  response: string;
}

export interface ChatHistoryResponse {
  history: ChatMessage[];
}

export interface Document {
  id: number;
  filename: string;
  original_filename: string;
  file_type: string;
  file_size: number;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  uploaded_at: string;
}

export interface DocumentStatus {
  id: number;
  filename: string;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  uploaded_at: string;
  processed_at?: string;
  error_message?: string;
}

export interface DocumentListResponse {
  documents: Document[];
}
