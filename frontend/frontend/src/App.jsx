import { useState } from "react";

function App() {
  const [description, setDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  async function recommend() {
    try {
      setLoading(true);

      const response = await fetch("/recommend", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            description,
          }),
        }
      );

      const data = await response.json();

      console.log("RESPONSE =", data);

      // alert(JSON.stringify(data));

      setResult(data);
    } catch (error) {
  console.error("FULL ERROR:", error);

  alert(error.message);
} finally {
      setLoading(false);
    }
  }

  return (
    <div
      style={{
        maxWidth: "1000px",
        margin: "auto",
        padding: "40px",
        fontFamily: "Arial",
      }}
    >
      <h1>Smart Ticket Assigner</h1>

      <textarea
        rows={8}
        style={{
          width: "100%",
          padding: "10px",
        }}
        placeholder="Enter ticket description..."
        value={description}
        onChange={(e) => setDescription(e.target.value)}
      />

      <br />
      <br />

      <button
        onClick={recommend}
        style={{
          padding: "10px 20px",
          cursor: "pointer",
        }}
      >
        {loading ? "Loading..." : "Recommend"}
      </button>
      {
        result?.error && (
          <div
            style={{
              marginTop: "20px",
              color: "red",
              fontWeight: "bold"
            }}
          >
            {result.error}
          </div>
        )
      }
      {result && !result.error && (
        <div
          style={{
            marginTop: "30px",
            border: "1px solid #444",
            padding: "20px",
            borderRadius: "10px",
          }}
        >
          <h2>Recommended Engineer</h2>

          <h1>{result.recommended_engineer}</h1>

          <p>
            <strong>Task Type:</strong>{" "}
            {result.task_type}
          </p>

          <h3>Reasoning</h3>

          <p>
            Similar Tickets:{" "}
            {result.reasoning.similar_tickets}
          </p>

          <p>
            Current Workload:{" "}
            {result.reasoning.current_workload}
          </p>

          <p>
            Score: {result.reasoning.score}
          </p>

          <hr />

          <h3>Top Candidates</h3>

          <table
            border="1"
            cellPadding="10"
            style={{
              width: "100%",
              borderCollapse: "collapse",
            }}
          >
            <thead>
              <tr>
                <th>Engineer</th>
                <th>Expertise</th>
                <th>Workload</th>
                <th>Score</th>
              </tr>
            </thead>

            <tbody>
              {result?.top_5?.map((candidate, index) => (
                <tr key={index}>
                  <td>{candidate.engineer}</td>
                  <td>{candidate.expertise}</td>
                  <td>{candidate.workload}</td>
                  <td>{candidate.score}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default App;