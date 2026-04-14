import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import ReactMarkdown from 'react-markdown';
import { Send, RefreshCw, User, Bot, GraduationCap } from 'lucide-react';

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState('');
  const messagesEndRef = useRef(null);

  useEffect(() => {
    // Generate simple random session ID on load
    startNewSession();
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages, isLoading]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const startNewSession = () => {
    const newSessionId = Math.random().toString(36).substring(2, 15);
    setSessionId(newSessionId);
    setMessages([{
      role: 'assistant',
      content: "Hello! Welcome to the Nursing College Admission Assistant. Are you interested in pursuing a nursing course here?"
    }]);
  };

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = input.trim();
    setInput('');
    
    // Add user message to UI
    const newMessages = [...messages, { role: 'user', content: userMessage }];
    setMessages(newMessages);
    setIsLoading(true);

    try {
      const response = await axios.post(`${API_URL}/chat`, {
        session_id: sessionId,
        message: userMessage
      });
      
      setMessages([...newMessages, { role: 'assistant', content: response.data.response }]);
    } catch (error) {
      console.error("Error sending message:", error);
      setMessages([...newMessages, { 
        role: 'assistant', 
        content: "Oops! I encountered an error. Please try again later." 
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-gray-100 font-sans">
      {/* Header */}
      <header className="bg-emerald-600 text-white p-4 shadow-md flex justify-between items-center z-10">
        <div className="flex items-center space-x-3">
          <div className="bg-white p-2 rounded-full">
            <GraduationCap className="text-emerald-600 w-6 h-6" />
          </div>
          <div>
            <h1 className="text-xl font-bold">Nursing Admission Assistant</h1>
            <p className="text-sm opacity-80">Online | Fast Responses</p>
          </div>
        </div>
        <button 
          onClick={startNewSession}
          className="flex items-center space-x-1 hover:bg-emerald-700 bg-emerald-500 px-3 py-2 rounded-lg transition"
          title="Restart Conversation"
        >
          <RefreshCw className="w-5 h-5" />
          <span className="hidden sm:inline">Restart</span>
        </button>
      </header>

      {/* Chat Area */}
      <main className="flex-1 overflow-y-auto p-4 space-y-4 scrollbar-hide bg-[url('https://transparenttextures.com/patterns/cubes.png')]">
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`flex max-w-[80%] sm:max-w-[70%] ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'} items-end`}>
              
              {/* Avatar */}
              <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center mx-2 shadow-sm ${msg.role === 'user' ? 'bg-blue-500 text-white' : 'bg-emerald-500 text-white'}`}>
                {msg.role === 'user' ? <User size={18} /> : <Bot size={18} />}
              </div>

              {/* Message Bubble */}
              <div className={`rounded-2xl p-4 shadow-md ${
                  msg.role === 'user' 
                    ? 'bg-blue-600 text-white rounded-br-none' 
                    : 'bg-white text-gray-800 rounded-bl-none border border-gray-100'
                }`}
              >
                {msg.role === 'user' ? (
                  <p className="whitespace-pre-wrap">{msg.content}</p>
                ) : (
                  <div className="prose prose-sm max-w-none text-gray-800 prose-p:leading-relaxed">
                    <ReactMarkdown>{msg.content}</ReactMarkdown>
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}
        
        {/* Typing indicator */}
        {isLoading && (
          <div className="flex justify-start">
            <div className="flex flex-row items-end">
              <div className="flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center mx-2 shadow-sm bg-emerald-500 text-white">
                <Bot size={18} />
              </div>
              <div className="bg-white rounded-2xl p-4 rounded-bl-none shadow-md border border-gray-100 flex space-x-1">
                <div className="w-2 h-2 bg-gray-400 rounded-full dot-animation"></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full dot-animation"></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full dot-animation"></div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </main>

      {/* Input Area */}
      <footer className="bg-gray-50 border-t border-gray-200 p-4">
        <form onSubmit={handleSend} className="max-w-4xl mx-auto flex items-end space-x-2">
          <div className="flex-1 bg-white rounded-2xl border border-gray-300 overflow-hidden shadow-sm focus-within:border-emerald-500 focus-within:ring-1 focus-within:ring-emerald-500 transition-all">
            <textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSend(e);
                }
              }}
              placeholder="Type your message... (Enter to send, Shift+Enter for new line)"
              className="w-full max-h-32 p-3 outline-none resize-none bg-transparent"
              rows={1}
              style={{ minHeight: '48px' }}
            />
          </div>
          <button 
            type="submit" 
            disabled={!input.trim() || isLoading}
            className="bg-emerald-600 hover:bg-emerald-700 disabled:bg-gray-400 text-white rounded-full p-3 shadow-md transition-colors flex-shrink-0 mb-1"
          >
            <Send className="w-5 h-5 ml-1" />
          </button>
        </form>
      </footer>
    </div>
  );
}

export default App;
