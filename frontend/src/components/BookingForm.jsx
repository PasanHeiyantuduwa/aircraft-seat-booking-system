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
    <form className="form" onSubmit={handleSubmit}>

      <select
        onChange={(e) =>
          setForm({
            ...form,
            ticketType: e.target.value
          })
        }
      >
        <option value="ECONOMY">Economy</option>
        <option value="BUSINESS">Business</option>
      </select>

      <input
        type="number"
        placeholder="Age"
        value={form.age}
        onChange={(e) =>
          setForm({
            ...form,
            age: Number(e.target.value)
          })
        }
      />

      <input
        type="number"
        placeholder="Group Size"
        value={form.groupSize}
        onChange={(e) =>
          setForm({
            ...form,
            groupSize: Number(e.target.value)
          })
        }
      />

      <label>
        <input
          type="checkbox"
          onChange={(e) =>
            setForm({
              ...form,
              hasChildren: e.target.checked
            })
          }
        />
        Has Children
      </label>

      <label>
        <input
          type="checkbox"
          onChange={(e) =>
            setForm({
              ...form,
              isSenior: e.target.checked
            })
          }
        />
        Senior
      </label>

      <label>
        <input
          type="checkbox"
          onChange={(e) =>
            setForm({
              ...form,
              extraLegroom: e.target.checked
            })
          }
        />
        Extra Legroom
      </label>

      <button type="submit">
        Book Seats
      </button>

    </form>
  );
}

export default BookingForm;