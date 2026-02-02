import axios from 'axios';
import {
  User,
  UserCreate,
  ChatRequest,
  ChatResponse,
  ChatHistoryResponse,
  DocumentListResponse,
  DocumentStatus,
  Document
} from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8888/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// User API
export const userAPI = {
  create: async (userData: UserCreate): Promise<User> => {
    const response = await api.post<User>('/users/', userData);
    return response.data;
  },

  get: async (userId: number): Promise<User> => {
    const response = await api.get<User>(`/users/${userId}`);
    return response.data;
  },

  list: async (): Promise<User[]> => {
    const response = await api.get<User[]>('/users/');
    return response.data;
  },

  delete: async (userId: number): Promise<void> => {
    await api.delete(`/users/${userId}`);
  },
};

// Chat API
export const chatAPI = {
  sendMessage: async (request: ChatRequest): Promise<ChatResponse> => {
    const response = await api.post<ChatResponse>('/chat/', request);
    return response.data;
  },

  getHistory: async (userId: number): Promise<ChatHistoryResponse> => {
    const response = await api.get<ChatHistoryResponse>(`/chat/history/${userId}`);
    return response.data;
  },

  clearHistory: async (userId: number): Promise<void> => {
    await api.delete(`/chat/history/${userId}`);
  },
};

// Document API
export const documentAPI = {
  upload: async (file: File, userId: number): Promise<Document> => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('user_id', userId.toString());

    const response = await api.post<Document>('/documents/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  getStatus: async (documentId: number): Promise<DocumentStatus> => {
    const response = await api.get<DocumentStatus>(`/documents/status/${documentId}`);
    return response.data;
  },

  list: async (userId: number): Promise<DocumentListResponse> => {
    const response = await api.get<DocumentListResponse>(`/documents/list/${userId}`);
    return response.data;
  },

  delete: async (documentId: number): Promise<void> => {
    await api.delete(`/documents/${documentId}`);
  },
};

export default api;
