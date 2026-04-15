import { useEffect, useState } from "react";
import API from "./services/api";
import {
  Chart as ChartJS,
  ArcElement,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend,
} from "chart.js";
import { Pie, Bar } from "react-chartjs-2";

ChartJS.register(ArcElement, BarElement, CategoryScale, LinearScale, Tooltip, Legend);

const Dashboard = () => {
  const [data, setData] = useState<any[]>([]);

  useEffect(() => {
    API.get("/results")
      .then((res) => setData(res.data))
      .catch((err) => console.error(err));
  }, []);

  // 🔥 Anomaly Count
  const anomalyCount = data.filter((d) => d.anomaly).length;
  const normalCount = data.length - anomalyCount;

  const pieData = {
    labels: ["Normal", "Anomaly"],
    datasets: [
      {
        data: [normalCount, anomalyCount],
        backgroundColor: ["green", "red"],
      },
    ],
  };

  // 🔥 Status Code Distribution
  const statusMap: any = {};
  data.forEach((d) => {
    statusMap[d.status] = (statusMap[d.status] || 0) + 1;
  });

  const barData = {
    labels: Object.keys(statusMap),
    datasets: [
      {
        label: "Status Count",
        data: Object.values(statusMap),
        backgroundColor: "blue",
      },
    ],
  };

return (
  <div className="container">
    <h1 className="title">🚀 Anomaly Detection Dashboard</h1>

    <div className="card-container">
      <div className="card">
        <h3>Total Requests</h3>
        <h2>{data.length}</h2>
      </div>

      <div className="card green">
        <h3>Normal</h3>
        <h2>{normalCount}</h2>
      </div>

      <div className="card red">
        <h3>Anomalies</h3>
        <h2>{anomalyCount}</h2>
      </div>
    </div>

    <div className="chart-container">
      <div className="chart-box">
        <h3>Anomaly Distribution</h3>
        <Pie data={pieData} />
      </div>

      <div className="chart-box">
        <h3>Status Codes</h3>
        <Bar data={barData} />
      </div>
    </div>
  </div>
);
};

export default Dashboard;