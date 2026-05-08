// src/api/index.js
import axios from 'axios';

// 统一导出后端基础地址
export const API_BASE = 'http://127.0.0.1:8000';

// 可选：封装 axios 实例（后续可统一添加拦截器）
export const apiClient = axios.create({
  baseURL: API_BASE,
});