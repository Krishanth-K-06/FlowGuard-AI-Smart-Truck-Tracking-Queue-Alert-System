import React, { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [trucks, setTrucks] = useState([]);
  const [cars, setCars] = useState([]);

  useEffect(() => {
    const fetchData = () => {
      axios.get("http://localhost:8000/trucks")
        .then((res) => setTrucks(res.data))
        .catch((err) => console.error("❌ Truck fetch error:", err));

      axios.get("http://localhost:8000/cars")
        .then((res) => setCars(res.data))
        .catch((err) => console.error("❌ Car fetch error:", err));
    };

    fetchData();
    const interval = setInterval(fetchData, 3000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="dashboard">
      <h1>🚦 Vehicle Idle Monitor</h1>

      <div className="section trucks">
        <h2>🚛 Trucks</h2>
        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Type</th>
                <th>Dock</th>
                <th>Idle (s)</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {trucks.map((t) => (
                <tr key={t.id} className={t.alert ? "alert" : ""}>
                  <td>{t.id}</td>
                  <td>{t.type}</td>
                  <td>{t.dock}</td>
                  <td>{t.idle_time}</td>
                  <td className="status">{t.alert ? "🚨" : "✅"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="section cars">
        <h2>🚗 Cars</h2>
        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Type</th>
                <th>Dock</th>
                <th>Idle (s)</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {cars.map((c) => (
                <tr key={c.id} className={c.alert ? "alert" : ""}>
                  <td>{c.id}</td>
                  <td className="placeholder">-</td>
                  <td className="placeholder">-</td>
                  <td>{c.idle_time}</td>
                  <td className="status">{c.alert ? "🚨" : "✅"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export default App;
