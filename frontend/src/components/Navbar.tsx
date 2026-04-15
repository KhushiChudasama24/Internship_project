// import { Link } from "react-router-dom";

// const Navbar = () => {
//   return (
//     <nav style={{ padding: "10px", background: "#eee" }}>
//       <Link to="/dashboard">Dashboard</Link> |{" "}
//       <Link to="/upload">Upload</Link> |{" "}
//       <Link to="/results">Results</Link>
//     </nav>
//   );
// };

// export default Navbar;






import { Link } from "react-router-dom";

const Navbar = () => {
  return (
    <nav style={{
      background: "#1e293b",
      padding: "15px",
      display: "flex",
      justifyContent: "space-between",
      color: "white"
    }}>
      <h2>Noginx Dashboard</h2>

      <div style={{ display: "flex", gap: "20px" }}>
        <Link to="/run-detection" style={{ color: "white", textDecoration: "none" }}>Run Detection</Link>
        <Link to="/dashboard" style={{ color: "white", textDecoration: "none" }}>Dashboard</Link>
        {/* <Link to="/upload" style={{ color: "white", textDecoration: "none" }}>Upload</Link> */}
        <Link to="/results" style={{ color: "white", textDecoration: "none" }}>Results</Link>
      </div>
    </nav>
  );
};

export default Navbar;