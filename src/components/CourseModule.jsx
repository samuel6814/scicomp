import React, { useState } from 'react';
import InteractiveQuiz from './InteractiveQuiz';

const CourseModule = ({ module }) => {
  const [visibleCount, setVisibleCount] = useState(5);

  if (!module) return <div>Select a module to begin.</div>;

  // Reset visible count when module changes
  React.useEffect(() => {
    setVisibleCount(5);
  }, [module.id]);

  return (
    <div className="module-container" style={{ maxWidth: '900px', margin: '0 auto' }}>
      <header className="module-header">
        <h1 className="module-title">{module.title}</h1>
        <p className="module-description">{module.description}</p>
      </header>

      <section className="content-section glass-panel" style={{ padding: '32px', marginBottom: '40px' }}>
        <h2 className="section-title">Study Material</h2>
        {/* We use basic dangerouslySetInnerHTML here since content is markdown-like raw HTML blocks in our data for simplicity. For a real app, a Markdown parser like ReactMarkdown would be used. */}
        <div 
          className="markdown-body"
          dangerouslySetInnerHTML={{ 
            __html: module.content
              .replace(/### (.*)/g, '<h3>$1</h3>')
              .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
              .replace(/\`(.*?)\`/g, '<code>$1</code>')
              .replace(/- (.*)/g, '<li>$1</li>')
              .replace(/(<li>.*<\/li>)/s, '<ul>$1</ul>')
              .replace(/\n\n/g, '</p><p>') 
          }} 
        />
      </section>

      <section className="quiz-section">
        <h2 className="section-title" style={{ display: 'flex', alignItems: 'center', gap: '12px', justifyContent: 'space-between' }}>
          <span style={{ color: 'var(--accent-purple)' }}>Interactive Quiz Bank</span>
          <span style={{ fontSize: '14px', color: 'var(--text-secondary)' }}>{module.quiz.length} Questions Available</span>
        </h2>
        {module.quiz.slice(0, visibleCount).map((q, index) => (
          <InteractiveQuiz key={q.id} question={q} index={index + 1} total={module.quiz.length} />
        ))}
        {visibleCount < module.quiz.length && (
          <div style={{ textAlign: 'center', marginTop: '32px' }}>
            <button 
              className="submit-btn" 
              onClick={() => setVisibleCount(prev => prev + 5)}
              style={{ background: 'transparent', border: '1px solid var(--accent-cyan)', color: 'var(--accent-cyan)' }}
            >
              Generate More Questions
            </button>
          </div>
        )}
      </section>
    </div>
  );
};

export default CourseModule;
