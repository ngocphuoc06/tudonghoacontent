"use client";

import { useState, useEffect } from "react";

const API_URL = "http://127.0.0.1:8000/api/videos";
const IDEAS_URL = "http://127.0.0.1:8000/api/ideas";

const t = {
  vi: {
    title: "AI Video Generator",
    subtitle: "Tạo video TikTok & Reels siêu tốc",
    modeAuto: "✨ AI Tự Viết",
    modeCustom: "✍️ Tự Nhập Kịch Bản",
    topicLabel: "Chủ đề (Topic) *",
    topicPlaceholder: "VD: 3 sự thật về vũ trụ...",
    suggestBtn: "💡 Gợi ý",
    suggesting: "Đang nghĩ...",
    selectIdea: "Bấm vào để chọn ý tưởng:",
    customScriptLabel: "Nhập Kịch Bản Của Bạn *",
    customScriptPlaceholder: "Xin chào các bạn, hôm nay mình sẽ kể về...",
    langLabel: "Ngôn ngữ Video",
    langVi: "Tiếng Việt",
    langEn: "English",
    voiceLabel: "Giọng đọc (Voice)",
    voiceViFemale: "Tiếng Việt - Hoài My (Nữ)",
    voiceEnFemale: "English - Aria (Nữ)",
    voiceEnMale: "English - Adam Viral (Cần ElevenLabs API)",
    bgVideoLabel: "Từ khóa Video Nền (Tùy chọn)",
    bgVideoPlaceholder: "VD: space, nature (Tiếng Anh)",
    submitBtn: "✨ Tạo Video Tự Động",
    processing: "Đang xử lý...",
    noVideos: "Chưa có video nào. Hãy tạo video đầu tiên của bạn!",
    statusProcessing: "Đang xử lý AI...",
    statusError: "Lỗi",
    statusPending: "Đang chờ...",
    uiLangToggle: "🇺🇸 English UI",
    requireTopicIdeas: "Vui lòng nhập từ khóa để lấy ý tưởng!",
    errorIdeas: "Lỗi khi gợi ý ý tưởng!",
    errorCreate: "Lỗi khi tạo video!",
    createTitle: "Chế độ tạo kịch bản",
    deleteConfirm: "Bạn có chắc chắn muốn xóa video này không?",
    errorDelete: "Lỗi khi xóa video!",
    deleteBtnTitle: "Xóa video",
    historyTitle: "Lịch sử tạo"
  },
  en: {
    title: "AI Video Generator",
    subtitle: "Create viral TikToks & Reels in seconds",
    modeAuto: "✨ Auto Script",
    modeCustom: "✍️ Custom Script",
    topicLabel: "Topic *",
    topicPlaceholder: "e.g., 3 facts about space...",
    suggestBtn: "💡 Ideas",
    suggesting: "Thinking...",
    selectIdea: "Click an idea to select:",
    customScriptLabel: "Enter Your Script *",
    customScriptPlaceholder: "Hello guys, today I will talk about...",
    langLabel: "Video Language",
    langVi: "Vietnamese",
    langEn: "English",
    voiceLabel: "Voice",
    voiceViFemale: "Vietnamese - Hoai My (Female)",
    voiceEnFemale: "English - Aria (Female)",
    voiceEnMale: "English - Adam Viral (Req. ElevenLabs API)",
    bgVideoLabel: "Background Video Keyword (Optional)",
    bgVideoPlaceholder: "e.g., space, nature",
    submitBtn: "✨ Generate Video",
    processing: "Processing...",
    noVideos: "No videos yet. Create your first video!",
    statusProcessing: "AI is processing...",
    statusError: "Error",
    statusPending: "Pending...",
    uiLangToggle: "🇻🇳 Giao diện Tiếng Việt",
    requireTopicIdeas: "Please enter a topic to get ideas!",
    errorIdeas: "Error generating ideas!",
    errorCreate: "Error creating video!",
    createTitle: "Script Mode",
    deleteConfirm: "Are you sure you want to delete this video?",
    errorDelete: "Error deleting video!",
    deleteBtnTitle: "Delete video",
    historyTitle: "History"
  }
};

export default function Home() {
  const [uiLang, setUiLang] = useState<"vi" | "en">("vi");
  const dict = t[uiLang];

  const [videos, setVideos] = useState<any[]>([]);
  const [topic, setTopic] = useState("");
  const [language, setLanguage] = useState("vi");
  const [voice, setVoice] = useState("hoaimy");
  const [videoQuery, setVideoQuery] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  
  const [scriptMode, setScriptMode] = useState("auto");
  const [customScript, setCustomScript] = useState("");
  const [ideas, setIdeas] = useState<string[]>([]);
  const [isFetchingIdeas, setIsFetchingIdeas] = useState(false);

  useEffect(() => {
    fetchVideos();
    const interval = setInterval(() => {
      fetchVideos();
    }, 3000);
    return () => clearInterval(interval);
  }, []);

  const fetchVideos = async () => {
    try {
      const res = await fetch(API_URL);
      const data = await res.json();
      setVideos(data);
    } catch (err) {
      console.error("Failed to fetch videos", err);
    }
  };

  const handleFetchIdeas = async () => {
    if (!topic) return alert(dict.requireTopicIdeas);
    setIsFetchingIdeas(true);
    try {
      const res = await fetch(IDEAS_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic, language: uiLang }), // Generate ideas in the UI language
      });
      const data = await res.json();
      setIdeas(data.ideas || []);
    } catch (err) {
      alert(dict.errorIdeas);
    } finally {
      setIsFetchingIdeas(false);
    }
  };

  const handleDelete = async (id: number) => {
    if (!confirm(dict.deleteConfirm)) return;
    try {
      await fetch(`${API_URL}/${id}`, { method: "DELETE" });
      fetchVideos();
    } catch (err) {
      alert(dict.errorDelete);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (scriptMode === "auto" && !topic) return;
    if (scriptMode === "custom" && !customScript) return;
    
    setIsSubmitting(true);
    try {
      await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          topic: scriptMode === "auto" ? topic : "Custom Script Video",
          language,
          voice,
          video_query: videoQuery || null,
          custom_script: scriptMode === "custom" ? customScript : null
        }),
      });
      setTopic("");
      setCustomScript("");
      setVideoQuery("");
      setIdeas([]);
      fetchVideos();
    } catch (err) {
      alert(dict.errorCreate);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="container">
      <div style={{ position: "absolute", top: "1.5rem", right: "2rem", display: "flex", gap: "0.5rem", alignItems: "center" }}>
        <span style={{ fontSize: "0.9rem", color: "#a1a1aa" }}>UI Language:</span>
        <button 
          onClick={() => setUiLang("vi")}
          style={{ 
            background: uiLang === "vi" ? "rgba(139, 92, 246, 0.4)" : "rgba(255,255,255,0.05)", 
            border: uiLang === "vi" ? "1px solid #8b5cf6" : "1px solid rgba(255,255,255,0.1)", 
            color: uiLang === "vi" ? "white" : "#a1a1aa", 
            padding: "0.4rem 0.8rem", 
            borderRadius: "0.5rem", 
            cursor: "pointer", 
            fontSize: "0.9rem" 
          }}
        >
          🇻🇳 Tiếng Việt
        </button>
        <button 
          onClick={() => setUiLang("en")}
          style={{ 
            background: uiLang === "en" ? "rgba(139, 92, 246, 0.4)" : "rgba(255,255,255,0.05)", 
            border: uiLang === "en" ? "1px solid #8b5cf6" : "1px solid rgba(255,255,255,0.1)", 
            color: uiLang === "en" ? "white" : "#a1a1aa", 
            padding: "0.4rem 0.8rem", 
            borderRadius: "0.5rem", 
            cursor: "pointer", 
            fontSize: "0.9rem" 
          }}
        >
          🇺🇸 English
        </button>
      </div>

      <header className="header">
        <h1>{dict.title}</h1>
        <p>{dict.subtitle}</p>
      </header>

      <main className="main-layout">
        <section>
          <div className="glass-card" style={{ marginBottom: "2rem", padding: "1.5rem" }}>
            <h2 style={{ marginBottom: "1.5rem", fontSize: "1.25rem", borderBottom: "1px solid rgba(255,255,255,0.1)", paddingBottom: "0.5rem" }}>{dict.historyTitle}</h2>
            <div className="video-grid">
              {videos.length === 0 && (
                <p style={{ color: "#a1a1aa", textAlign: "center", padding: "2rem" }}>
                  {dict.noVideos}
                </p>
              )}
              
              {videos.map(video => (
                <div key={video.id} className="glass-card video-item" style={{ padding: 0 }}>
                  <button 
                    onClick={() => handleDelete(video.id)}
                    className="delete-btn"
                    title={dict.deleteBtnTitle}
                  >
                    🗑️
                  </button>
                  {video.status === "completed" && video.file_path ? (
                    <video src={`http://127.0.0.1:8000/${video.file_path.replace(/\\/g, '/')}`} controls style={{ height: "400px", background: "black" }} />
                  ) : (
                    <div style={{ height: "400px", display: "flex", alignItems: "center", justifyContent: "center", background: "rgba(0,0,0,0.5)" }}>
                      {video.status === "processing" ? (
                        <div style={{ textAlign: "center" }}>
                          <div className="spinner" style={{ width: "2rem", height: "2rem", borderWidth: "3px", marginBottom: "0.5rem" }}></div>
                          <p style={{fontSize:"0.85rem"}}>{dict.statusProcessing}</p>
                        </div>
                      ) : video.status === "failed" ? (
                        <p style={{ color: "#f87171", padding: "1rem", textAlign: "center", fontSize: "0.75rem", overflow: "auto", maxHeight: "250px" }}>{dict.statusError}: {video.error_message}</p>
                      ) : (
                        <p style={{fontSize:"0.85rem"}}>{dict.statusPending}</p>
                      )}
                    </div>
                  )}
                  
                  <div className="video-info" style={{padding:"0.75rem"}}>
                    <h3 className="video-title" style={{fontSize:"0.95rem"}}>{video.topic}</h3>
                    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: "0.5rem" }}>
                      <span className={`status-badge status-${video.status}`} style={{fontSize:"0.65rem"}}>
                        {video.status}
                      </span>
                      <span style={{ fontSize: "0.7rem", color: "#a1a1aa" }}>ID: {video.id}</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section>
          <div className="glass-card" style={{ marginBottom: "2rem" }}>
            <h2 style={{ marginBottom: "1.5rem", fontSize: "1.5rem" }}>{dict.createTitle}</h2>
            
            <div style={{ display: "flex", gap: "1rem", marginBottom: "1.5rem" }}>
              <button 
                type="button" 
                onClick={() => setScriptMode("auto")}
                className="btn-primary"
                style={{ 
                  background: scriptMode === "auto" ? "linear-gradient(to right, #8b5cf6, #d946ef)" : "rgba(255,255,255,0.1)",
                  border: scriptMode === "auto" ? "none" : "1px solid rgba(255,255,255,0.2)",
                  color: scriptMode === "auto" ? "white" : "#a1a1aa"
                }}
              >
                {dict.modeAuto}
              </button>
              <button 
                type="button" 
                onClick={() => setScriptMode("custom")}
                className="btn-primary"
                style={{ 
                  background: scriptMode === "custom" ? "linear-gradient(to right, #8b5cf6, #d946ef)" : "rgba(255,255,255,0.1)",
                  border: scriptMode === "custom" ? "none" : "1px solid rgba(255,255,255,0.2)",
                  color: scriptMode === "custom" ? "white" : "#a1a1aa"
                }}
              >
                {dict.modeCustom}
              </button>
            </div>

            <form onSubmit={handleSubmit}>
              {scriptMode === "auto" ? (
                <div className="form-group">
                  <label>{dict.topicLabel}</label>
                  <div style={{ display: "flex", gap: "0.5rem" }}>
                    <input 
                      type="text" 
                      className="form-control" 
                      placeholder={dict.topicPlaceholder}
                      value={topic}
                      onChange={(e) => setTopic(e.target.value)}
                      required={scriptMode === "auto"}
                    />
                    <button 
                      type="button" 
                      onClick={handleFetchIdeas}
                      disabled={isFetchingIdeas}
                      style={{ padding: "0.75rem", background: "rgba(139, 92, 246, 0.2)", color: "#c4b5fd", border: "1px solid rgba(139, 92, 246, 0.5)", borderRadius: "0.75rem", cursor: "pointer", whiteSpace: "nowrap" }}
                    >
                      {isFetchingIdeas ? dict.suggesting : dict.suggestBtn}
                    </button>
                  </div>
                  
                  {ideas.length > 0 && (
                    <div style={{ marginTop: "1rem", background: "rgba(0,0,0,0.3)", padding: "1rem", borderRadius: "0.75rem", border: "1px solid rgba(255,255,255,0.1)" }}>
                      <p style={{ fontSize: "0.9rem", color: "#a1a1aa", marginBottom: "0.5rem" }}>{dict.selectIdea}</p>
                      <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                        {ideas.map((idea, idx) => (
                          <li 
                            key={idx} 
                            onClick={() => setTopic(idea)}
                            style={{ padding: "0.75rem", background: "rgba(255,255,255,0.05)", borderRadius: "0.5rem", fontSize: "0.95rem", cursor: "pointer", transition: "background 0.2s" }}
                            onMouseOver={(e) => e.currentTarget.style.background = "rgba(139, 92, 246, 0.3)"}
                            onMouseOut={(e) => e.currentTarget.style.background = "rgba(255,255,255,0.05)"}
                          >
                            {idea}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              ) : (
                <div className="form-group">
                  <label>{dict.customScriptLabel}</label>
                  <textarea 
                    className="form-control" 
                    placeholder={dict.customScriptPlaceholder}
                    rows={5}
                    value={customScript}
                    onChange={(e) => setCustomScript(e.target.value)}
                    required={scriptMode === "custom"}
                  ></textarea>
                </div>
              )}

              <div className="form-group">
                <label>{dict.langLabel}</label>
                <select className="form-control" value={language} onChange={(e) => setLanguage(e.target.value)}>
                  <option value="vi">{dict.langVi}</option>
                  <option value="en">{dict.langEn}</option>
                </select>
              </div>

              <div className="form-group">
                <label>{dict.voiceLabel}</label>
                <select className="form-control" value={voice} onChange={(e) => setVoice(e.target.value)}>
                  <option value="hoaimy">{dict.voiceViFemale}</option>
                  <option value="aria">{dict.voiceEnFemale}</option>
                  <option value="adam">{dict.voiceEnMale}</option>
                </select>
              </div>

              <div className="form-group">
                <label>{dict.bgVideoLabel}</label>
                <input 
                  type="text" 
                  className="form-control" 
                  placeholder={dict.bgVideoPlaceholder}
                  value={videoQuery}
                  onChange={(e) => setVideoQuery(e.target.value)}
                />
              </div>

              <button type="submit" className="btn-primary" disabled={isSubmitting}>
                {isSubmitting ? (
                  <><span className="spinner"></span> {dict.processing}</>
                ) : dict.submitBtn}
              </button>
            </form>
          </div>
        </section>
      </main>
    </div>
  );
}
