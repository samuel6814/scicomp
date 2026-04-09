import React from 'react';

const Sidebar = ({ courses, activeModule, setActiveModule }) => {
  return (
    <aside className="sidebar">
      <div className="logo-section">
        <div className="logo-text">CodePulse</div>
      </div>
      
      <div style={{ padding: '0 12px', marginTop: '16px', fontSize: '12px', color: 'var(--text-secondary)', textTransform: 'uppercase', letterSpacing: '1px' }}>
        Active Courses
      </div>
      
      <nav className="nav-menu">
        {courses.map((course) => (
          <button
            key={course.id}
            className={`nav-item ${activeModule === course.id ? 'active' : ''}`}
            onClick={() => setActiveModule(course.id)}
          >
            <div style={{ width: '8px', height: '8px', borderRadius: '50%', background: activeModule === course.id ? 'var(--accent-cyan)' : 'var(--text-secondary)' }}></div>
            {course.title}
          </button>
        ))}
      </nav>
      
      <div style={{ marginTop: 'auto', padding: '16px', background: 'rgba(255,255,255,0.02)', borderRadius: '12px', border: '1px solid var(--border-color)' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
          <div style={{ width: '32px', height: '32px', borderRadius: '50%', background: 'linear-gradient(135deg, var(--accent-cyan), var(--accent-purple))' }}></div>
          <div>
            <div style={{ fontWeight: 'bold', fontSize: '14px' }}>Student</div>
            <div style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>Exam Prep</div>
          </div>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
