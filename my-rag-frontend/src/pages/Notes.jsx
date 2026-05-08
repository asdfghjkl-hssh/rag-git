// src/pages/Notes.jsx
import { useState, useEffect } from 'react'; // 补全导入
import axios from 'axios';
import { API_BASE } from '../api/index'; // 从统一配置导入

export default function Notes() {
  const [content, setContent] = useState('');
  const [notes, setNotes] = useState([]);

  useEffect(() => {
    axios.get(`${API_BASE}/notes/list`).then(res => setNotes(res.data));
  }, []);

  const save = async () => {
    await axios.post(`${API_BASE}/notes/create?content=${content}`);
    setContent('');
    axios.get(`${API_BASE}/notes/list`).then(res => setNotes(res.data));
  };

  const del = async (id) => {
    await axios.delete(`${API_BASE}/notes/delete?id=${id}`);
    setNotes(notes.filter(item => item.id !== id));
  };

  return (
    <div className="notes-page">
      <h2>个人笔记</h2>
      <textarea value={content} onChange={(e) => setContent(e.target.value)} placeholder="写笔记..."></textarea>
      <button onClick={save}>保存笔记</button>
      {notes.map(item => (
        <div key={item.id} className="note-card">
          {item.content}
          <button className="delete-btn" onClick={() => del(item.id)}>删除</button>
        </div>
      ))}
    </div>
  );
}