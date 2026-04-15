// import { useState } from "react";
// import API from "./services/api";

// const Upload = () => {
//   const [file, setFile] = useState<File | null>(null);

//   const handleUpload = async () => {
//     if (!file) return alert("Select file");

//     const formData = new FormData();
//     formData.append("file", file);

//     await API.post("/upload", formData);

//     alert("Uploaded!");
//     window.location.href = "/results";
//   };

//   return (
//     <div>
//       <h1>Upload Logs</h1>

//       <input type="file" onChange={(e) => setFile(e.target.files?.[0] || null)} />

//       <button onClick={handleUpload}>Upload</button>
//     </div>
//   );
// };

// export default Upload;


import { useState } from "react";
import API from "./services/api";

const Upload = () => {
  const [file, setFile] = useState<any>(null);
  const [message, setMessage] = useState("");

  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      await API.post("/upload", formData);
      setMessage("✅ File uploaded and processed successfully!");
    } catch (err) {
      setMessage("❌ Upload failed");
    }
  };

return (
  <div className="upload-container">
    <div className="upload-box">
      <h1 className="upload-title">📂 Upload Log File</h1>

      <input
        className="file-input"
        type="file"
        onChange={(e) => setFile(e.target.files?.[0])}
      />

      <br />

      <button className="upload-btn" onClick={handleUpload}>
        Upload
      </button>

      {/* <p className="upload-message">{message}</p> */}
      <p className="upload-message" style={{ color: message.includes("✅") ? "green" : "red" }}>
  {message}
</p>

    </div>
  </div>
);
};

export default Upload;
























