import { useEffect } from "react";
import { useNavigate } from "react-router-dom";

const RunDetection: React.FC = () => {
  const navigate = useNavigate();

  useEffect(() => {
    const runDetection = async (): Promise<void> => {
      try {
        await fetch("http://127.0.0.1:8000/run-detection");
        navigate("/results"); // redirect after completion
      } catch (error) {
        console.error("Error running detection:", error);
      }
    };

    runDetection();
  }, [navigate]);

  return (
    <div style={{ padding: "20px" }}>
      <h2>🔄 Running anomaly detection... Please wait</h2>
    </div>
  );
};

export default RunDetection;