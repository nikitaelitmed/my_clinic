import { useEffect, useState } from "react";
import { api } from "./api";

export default function Patients() {
  const [patients, setPatients] = useState([]);

  useEffect(() => {
    api.get("patients/").then((res) => setPatients(res.data));
  }, []);

  return (
    <div>
      <h2>Пациенты</h2>
      <ul>
        {patients.map((p) => (
          <li key={p.id}>{p.full_name} ({p.birth_date})</li>
        ))}
      </ul>
    </div>
  );
}
