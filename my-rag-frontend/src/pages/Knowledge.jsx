import axios from 'axios';
import { API_BASE } from '../api/index';

export default function Knowledge() {
  const uploadFile = async (e) => {
    try {
      const file = e.target.files[0];
      if (!file) return;

      const formData = new FormData();
      formData.append('file', file);
      const res = await axios.post(`${API_BASE}/knowledge/upload`, formData);
      alert(res.data.msg);
      // 上传成功后清空input，支持重复上传
      e.target.value = '';
    } catch (error) {
      console.error(error);
      alert("上传失败：" + (error.response?.data?.msg || error.message));
    }
  };

  return (
    <div className="upload-page">
      <h2>个人知识库</h2>
      <div className="upload-card">
        <input type="file" accept=".txt" onChange={uploadFile} id="file" className="file-input" />
        <label htmlFor="file" className="upload-btn">上传 TXT 文件</label>
        <p className="upload-tip">仅支持纯文本 TXT 格式</p>
      </div>
    </div>
  );
}