import { useState, useRef, useEffect } from 'react'
import './App.css'

interface Message {
  role: 'user' | 'assistant';
  content: string;
}

const translations = {
  title: 'Temple AI Assistant',
  welcome: 'Namaste! I am your Temple AI Assistant. How may I help you?',
  placeholder: 'Type your question here...',
  send: 'Send',
  emergency: 'EMERGENCY',
  typing: 'Typing...',
  error: 'I apologize, but I am unable to connect to the server. Please ensure the backend is running.'
};

function App() {
  const [messages, setMessages] = useState<Message[]>([
    { role: 'assistant', content: translations.welcome }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const t = translations;

  const handleSend = async (customMsg?: string) => {
    const messageToSend = customMsg || input;
    if (!messageToSend.trim()) return;

    const userMsg: Message = { role: 'user', content: messageToSend };
    setMessages(prev => [...prev, userMsg]);
    if (!customMsg) setInput('');
    setIsLoading(true);

    try {
      const response = await fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: messageToSend,
        }),
      });
      const data = await response.json();
      setMessages(prev => [...prev, { role: 'assistant', content: data.reply }]);
    } catch (error) {
      const errMsg = t.error;
      setMessages(prev => [...prev, { role: 'assistant', content: errMsg }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
        <div>
          <h1>{t.title}</h1>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
          <button className="emergency-btn" onClick={() => handleSend('I need emergency help.')}>{t.emergency}</button>
        </div>
      </div>

      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
        {isLoading && <div className="message assistant">{t.typing}</div>}
        <div ref={messagesEndRef} />
      </div>

      <div className="chat-input-area">
        <input
          type="text"
          className="chat-input"
          placeholder={t.placeholder}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
        />
        <button className="send-btn" onClick={() => handleSend()} disabled={isLoading}>
          {t.send}
        </button>
      </div>
    </div>
  )
}

export default App
