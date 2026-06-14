import { useState } from "react";

function App() {

  const [description, setDescription] = useState("");
  const [result, setResult] = useState(null);

  async function recommend() {

    const response = await fetch(
      "http://127.0.0.1:8000/recommend",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          description
        })
      }
    );

    const data = await response.json();

    console.log("API RESPONSE:", data);

    setResult(data);
  }

  return (
  <div style={{ padding: "30px" }}>

    <h1>Smart Ticket Assigner</h1>

    <textarea
      rows={8}
      cols={80}
      value={description}
      onChange={(e) =>
        setDescription(e.target.value)
      }
    />

    <br />
    <br />

    <button onClick={recommend}>
      Recommend
    </button>

    {result && (
      <div
        style={{
          marginTop: "30px",
          padding: "20px",
          border: "1px solid #444",
          borderRadius: "10px",
          textAlign: "left"
        }}
      >

        <h2>Recommended Engineer</h2>

        <h1>
          {result.recommended_engineer}
        </h1>

        <p>
          Task Type: {result.task_type}
        </p>

        <hr />

        <h3>Reasoning</h3>

        <p>
          Similar Tickets:
          {result.reasoning.similar_tickets}
        </p>

        <p>
          Current Workload:
          {result.reasoning.current_workload}
        </p>

        <p>
          Score:
          {result.reasoning.score}
        </p>

        <hr />

        <h3>
          Alternative Candidates
        </h3>

        <ul>
          {result.top_5.map(
            (candidate, index) => (
              <li key={index}>
                {candidate.engineer}
                {" - Score: "}
                {candidate.score}
              </li>
            )
          )}
        </ul>

      </div>
    )}

  </div>
);
}

export default App;