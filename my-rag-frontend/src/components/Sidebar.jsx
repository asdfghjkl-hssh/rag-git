// src/components/Sidebar.jsx
import { Link, useLocation } from 'react-router-dom';

export default function Sidebar() {
  const location = useLocation();

  const navItems = [
    { id: 'chat', name: 'AI 对话', icon: '', path: '/' },
    { id: 'knowledge', name: '个人知识库', icon: '', path: '/knowledge' },
    { id: 'history', name: '问答历史', icon: '', path: '/history' },
    { id: 'notes', name: '个人笔记', icon: '', path: '/notes' }
  ];

  return (
    <div className="sidebar">
      <div className="logo">
        <h2>本地知识库</h2>
      </div>
      <div className="nav-menu">
        {navItems.map((item) => (
          <Link
            key={item.id}
            to={item.path}
            className={`nav-item ${location.pathname === item.path ? 'active' : ''}`}
          >
            <span className="nav-icon">{item.icon}</span>
            <span className="nav-text">{item.name}</span>
          </Link>
        ))}
      </div>
    </div>
  );
}