import { BrowserRouter as Router, Route, Routes, useNavigate } from "react-router-dom";
import SensorPage from "./SensorPage";
import Fi from "./Figure_12.png";
import "./App.css";
import Header from "./Header";

function HomePage() {
  const navigate = useNavigate();
  const sensors = Array.from({ length: 17 }, (_, i) => `s${i + 1}`); // S1 to S17

  return (
    <div className="App">
    <Header /> {/* Reusable Header */}

      {/* Main Body */}
      <div className="App-body">
        {/* Left: Sensor Buttons */}
        <div className="sensor-section">
          <h3 className="sens">Sensors</h3>
          <div className="sensor-buttons">
            {sensors.map((sensor) => (
              <button key={sensor} className="sensor-button" onClick={() => navigate(`/sensor/${sensor}`)}>
                {sensor}
              </button>
            ))}
          </div>
        </div>

        {/* Center: Project Buttons */}
        <div className="project-buttons">
          <button className="project-button">Vibrational Analysis of Skyscrapper</button>
          <button className="project-button">Hauz Khas, Delhi</button>
          <button className="project-button">Temp(C): 30/ Humidity: 31%</button>
        </div>

        {/* Right: Structure Image */}
        <div className="structure-section">
          <img src={Fi} className="struc" alt="Structure" />
        </div>
      </div>
    </div>
  );
}

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/sensor/:sensorId" element={<SensorPage />} />
      </Routes>
    </Router>
  );
}

export default App;
