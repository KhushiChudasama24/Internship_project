
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "./Dashboard";
// import Upload from "./Upload";
import Results from "./Results";
import Navbar from "./components/Navbar";
import RunDetection from "./RunDetection";

function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path="/dashboard" element={<Dashboard />} />
        {/* <Route path="/upload" element={<Upload />} /> */}
        <Route path="/results" element={<Results />} />
        <Route path="/run-detection" element={<RunDetection />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;








