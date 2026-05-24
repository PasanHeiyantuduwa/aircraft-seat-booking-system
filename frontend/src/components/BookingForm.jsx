import { useState } from "react";

function BookingForm({ onBook }) {
  const [form, setForm] = useState({
    ticketType: "ECONOMY",
    groupSize: 1,
    age: 25,
    hasChildren: false,
    isSenior: false,
    extraLegroom: false
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    onBook(form);
  };

  return (
    <form
      className="form"
      onSubmit={handleSubmit}
      style={{
        maxWidth: "420px",
        margin: "20px auto",
        padding: "24px",
        borderRadius: "12px",
        backgroundColor: "#ffffff",
        boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
        display: "flex",
        flexDirection: "column",
        gap: "18px"
      }}
    >
      <h2
        style={{
          textAlign: "center",
          margin: 0,
          color: "#1f2937"
        }}
      >
        Seat Booking Form
      </h2>

      <label
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "6px",
          fontWeight: "600",
          color: "#374151"
        }}
      >
        Ticket Type
        <select
          value={form.ticketType}
          onChange={(e) =>
            setForm({
              ...form,
              ticketType: e.target.value
            })
          }
          style={{
            padding: "10px",
            borderRadius: "8px",
            border: "1px solid #d1d5db",
            fontSize: "14px"
          }}
        >
          <option value="ECONOMY">Economy</option>
          <option value="BUSINESS">Business</option>
        </select>
      </label>

      <label
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "6px",
          fontWeight: "600",
          color: "#374151"
        }}
      >
        Age
        <input
          type="number"
          placeholder="Enter age"
          value={form.age}
          onChange={(e) =>
            setForm({
              ...form,
              age: Number(e.target.value)
            })
          }
          style={{
            padding: "10px",
            borderRadius: "8px",
            border: "1px solid #d1d5db",
            fontSize: "14px"
          }}
        />
      </label>

      <label
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "6px",
          fontWeight: "600",
          color: "#374151"
        }}
      >
        Group Size
        <input
          type="number"
          placeholder="Enter group size"
          value={form.groupSize}
          onChange={(e) =>
            setForm({
              ...form,
              groupSize: Number(e.target.value)
            })
          }
          style={{
            padding: "10px",
            borderRadius: "8px",
            border: "1px solid #d1d5db",
            fontSize: "14px"
          }}
        />
      </label>

      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "12px",
          padding: "10px 0"
        }}
      >
        <label
          style={{
            display: "flex",
            alignItems: "center",
            gap: "10px",
            color: "#374151",
            fontWeight: "500"
          }}
        >
          <input
            type="checkbox"
            checked={form.hasChildren}
            onChange={(e) =>
              setForm({
                ...form,
                hasChildren: e.target.checked
              })
            }
          />
          Has Children
        </label>

        <label
          style={{
            display: "flex",
            alignItems: "center",
            gap: "10px",
            color: "#374151",
            fontWeight: "500"
          }}
        >
          <input
            type="checkbox"
            checked={form.isSenior}
            onChange={(e) =>
              setForm({
                ...form,
                isSenior: e.target.checked
              })
            }
          />
          Senior Citizen
        </label>

        <label
          style={{
            display: "flex",
            alignItems: "center",
            gap: "10px",
            color: "#374151",
            fontWeight: "500"
          }}
        >
          <input
            type="checkbox"
            checked={form.extraLegroom}
            onChange={(e) =>
              setForm({
                ...form,
                extraLegroom: e.target.checked
              })
            }
          />
          Extra Legroom
        </label>
      </div>

      <button
        type="submit"
        style={{
          padding: "12px",
          border: "none",
          borderRadius: "8px",
          backgroundColor: "#2563eb",
          color: "#ffffff",
          fontWeight: "600",
          fontSize: "15px",
          cursor: "pointer",
          transition: "0.2s ease"
        }}
      >
        Book Seats
      </button>
    </form>
  );
}

export default BookingForm;