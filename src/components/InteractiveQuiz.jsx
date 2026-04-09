import React, { useState } from 'react';

const InteractiveQuiz = ({ question, index, total }) => {
  const [selectedOpt, setSelectedOpt] = useState(null);
  const [textAnswer, setTextAnswer] = useState('');
  const [submitted, setSubmitted] = useState(false);
  const [isCorrect, setIsCorrect] = useState(false);

  const handleSubmit = () => {
    if (question.type === 'mcq') {
      setIsCorrect(selectedOpt === question.answer);
    } else {
      setIsCorrect(textAnswer.trim() === question.answer.trim());
    }
    setSubmitted(true);
  };

  const letters = ['A', 'B', 'C', 'D'];

  return (
    <div className="quiz-card glass-panel">
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '16px', color: 'var(--text-secondary)' }}>
        <span>Question {index}</span>
        <span>{index} of {total}</span>
      </div>
      
      <div className="quiz-question">{question.question}</div>

      {question.type === 'mcq' ? (
        <div className="options-grid">
          {question.options.map((opt, idx) => (
            <button
              key={idx}
              className={"option-btn " + (selectedOpt === idx ? 'selected' : '') + " " + (submitted ? (idx === question.answer ? 'correct' : selectedOpt === idx ? 'wrong' : '') : '')}
              onClick={() => {
                if (!submitted) setSelectedOpt(idx);
              }}
              disabled={submitted}
            >
              <div className="option-label">{letters[idx]}</div>
              <span>{opt}</span>
            </button>
          ))}
        </div>
      ) : (
        <div>
          <input
            type="text"
            className="text-input-quiz neon-border"
            placeholder={question.placeholder}
            value={textAnswer}
            onChange={(e) => setTextAnswer(e.target.value)}
            disabled={submitted}
          />
        </div>
      )}

      {!submitted ? (
        <button 
          className="submit-btn"
          disabled={question.type === 'mcq' ? selectedOpt === null : textAnswer.trim() === ''}
          onClick={handleSubmit}
        >
          Submit Answer
        </button>
      ) : (
        <div className={"feedback-msg " + (isCorrect ? 'feedback-correct' : 'feedback-wrong')}>
          {isCorrect 
            ? '✅ Correct! Great job.' 
            : "❌ Incorrect. The correct answer is: " + (question.type === 'mcq' ? question.options[question.answer] : question.answer)}
        </div>
      )}
    </div>
  );
};

export default InteractiveQuiz;
