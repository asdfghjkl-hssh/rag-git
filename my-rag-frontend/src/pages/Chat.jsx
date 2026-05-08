import { useState, useEffect } from 'react';
import axios from 'axios';
import { API_BASE } from '../api/index';

export default function Chat() {
  const [question, setQuestion] = useState('');
  const [chatList, setChatList] = useState([]);

  // 加载历史对话
  useEffect(() => {
    const loadChats = async () => {
      try {
        const res = await axios.get(`${API_BASE}/chat/list`);
        setChatList(res.data);
      } catch (err) {}
    };
    loadChats();
  }, []);

  // 提问AI
  const askAI = async () => {
    if (!question) return;
    try {
      // 调用接口
      const res = await axios.post(`${API_BASE}/chat/ask?question=${question}`);
      const newChat = {
        question: question,
        answer: res.data.回答
      };
      // 更新列表
      setChatList([...chatList, newChat]);
      setQuestion('');
    } catch (error) {
      alert("请求失败！");
      console.error(error);
    }
  };

  return (
    <div className="chat-page">
      <div className="chat-container">
        {chatList.map((item, index) => (
          <div key={item.id || index} className="answer-card">
            <div className="answer-header">用户：{item.question}</div>
            <div className="answer-content">Ai:{item.answer}</div>
            <button className="save-btn">⭐ 收藏</button>
          </div>
        ))}
      </div>

      <div className="input-area">
        <input
          value={question}
          // ✅ 修复这里！之前写错了
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="输入问题"
          className="question-input"
        />
        <button className="send-btn" onClick={askAI}>发送</button>
      </div>
    </div>
  );
}