// src/pages/History.jsx
import { useState, useEffect } from 'react'; // 补全导入
import axios from 'axios';
import { API_BASE } from '../api/index'; // 从统一配置导入

export default function History() {
  const [list, setList] = useState([]);

  useEffect(() => {
    axios.get(`${API_BASE}/conversations/list`).then(res => setList(res.data));
  }, []);

  const del = async (id) => {
    await axios.delete(`${API_BASE}/conversations/delete?id=${id}`);
    setList(list.filter(item => item.id !== id));
  };

  return (
    <div className="history-page">
      <h2>收藏的对话问答历史</h2>
      {list.map(item => (
        <div key={item.id} className="history-card">
          <div>用户：{item.question}</div>
          <div>Ai回复：{item.answer}</div>
          <button className="delete-btn" onClick={() => del(item.id)}>删除</button>
        </div>
      ))}
    </div>
  );
}