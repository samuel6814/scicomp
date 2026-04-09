import { useState } from 'react'
import Sidebar from './components/Sidebar'
import CourseModule from './components/CourseModule'
import { courseData } from './data/courseData'
import './App.css'

function App() {
  const [activeModule, setActiveModule] = useState(courseData[0].id)

  const activeCourse = courseData.find(c => c.id === activeModule)

  return (
    <div className="app-container">
      <Sidebar 
        courses={courseData} 
        activeModule={activeModule} 
        setActiveModule={setActiveModule} 
      />
      <main className="main-content">
        <CourseModule module={activeCourse} />
      </main>
    </div>
  )
}

export default App
