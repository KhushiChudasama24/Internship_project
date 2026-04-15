import { useEffect, useState } from "react";
import API from "./services/api";

const Results = () => {
  const [data, setData] = useState<any[]>([]);

  useEffect(() => {
    API.get("/results")
      .then((res) => {
        console.log("API DATA:", res.data); 
        setData(res.data);
      })
      .catch((err) => console.error(err));
  }, []);

  // return (
  //   <div>
  //     <h1>Detection Results</h1>











  
  //     <table border={1}>
  //       <thead>
  //         <tr>
  //           <th>Status</th>
  //           <th>Size</th>
  //           <th>Method</th>
  //           <th>Anomaly</th>
  //         </tr>
  //       </thead>

  //       <tbody>
  //         {data.map((row, index) => (
  //           <tr
  //             key={index}
  //             style={{
  //               backgroundColor: row.anomaly ? "#ffcccc" : "white",
  //             }}
  //           >
  //             <td>{row.status}</td>
  //             <td>{row.size}</td>
  //             <td>{row.method}</td>
  //             <td>{row.anomaly ? "Yes" : "No"}</td>
  //           </tr>
  //         ))}
  //       </tbody>
  //     </table>
  //   </div>
  // );


  return (
  <div className="results-container">
    <h1>Detection Results</h1>

    <div className="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>Status</th>
            <th>Size</th>
            <th>Method</th>
            <th>Anomaly</th>
          </tr>
        </thead>
        <tbody>
          {data.length === 0 ? (
            <tr>
              <td colSpan={4}>
                <div className="empty-state">— NO DATA —</div>
              </td>
            </tr>
          ) : (
            data.map((row, index) => (
              <tr key={index} className={row.anomaly ? "row-anomaly" : "row-normal"}>
                <td>{row.status}</td>
                <td>{row.size}</td>
                <td><span className="method-badge">{row.method}</span></td>
                <td>
                  <span className={`badge ${row.anomaly ? "badge-anomaly" : "badge-normal"}`}>
                    {row.anomaly ? "Anomaly" : "Normal"}
                  </span>
                </td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  </div>
);



};

export default Results;