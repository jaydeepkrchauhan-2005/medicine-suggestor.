document.getElementById("medicineForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  
  const symptoms = document.getElementById("symptoms").value;

  const response = await fetch("http://127.0.0.1:5000/get_medicine", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ symptoms })
  });

  const data = await response.json();

  const outputDiv = document.getElementById("output");
  outputDiv.innerHTML = "";

  if (typeof data.medicine === "string") {
    outputDiv.innerHTML = `<p>${data.medicine}</p>`;
  } else {
    data.medicine.forEach(med => {
      const card = document.createElement("div");
      card.className = "medicine-card";
      card.innerHTML = `
        <h3>${med.medicine}</h3>
        <p><strong>Use:</strong> ${med.use}</p>
        <p><strong>Dose:</strong> ${med.dose}</p>
      `;
      outputDiv.appendChild(card);
    });
  }
});
