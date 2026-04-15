
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "./Dashboard";
// import Upload from "./Upload";
import Results from "./Results";
import Navbar from "./components/Navbar";

function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path="/dashboard" element={<Dashboard />} />
        {/* <Route path="/upload" element={<Upload />} /> */}
        <Route path="/results" element={<Results />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;








