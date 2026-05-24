import { useEffect, useState } from "react";

import api from "./api";

import SeatMap from "./components/SeatMap";
import BookingForm from "./components/BookingForm";
import Legend from "./components/Legend";

function App() {

  const [seats, setSeats] = useState([]);

  useEffect(() => {
    loadSeats();
  }, []);

  const loadSeats = async () => {

    const res = await api.get("/seats");

    setSeats(res.data);
  };

  const handleBooking = async (form) => {

    try {

      const res = await api.post("/book", form);

      setSeats(res.data.updatedSeats);

      // -----------------------------------
      // FAILED RESPONSE
      // -----------------------------------

      if (!res.data.success) {

        alert(
          res.data.message || "Invalid booking request"
        );

        return;
      }

      // -----------------------------------
      // INVALID SEAT RESPONSE
      // -----------------------------------

      if (
        !res.data.allocatedSeats ||
        !Array.isArray(res.data.allocatedSeats) ||
        res.data.allocatedSeats.length === 0
      ) {

        alert("Invalid booking request");

        return;
      }

      // -----------------------------------
      // SUCCESS
      // -----------------------------------

      alert(
        "Successfully allocated seats - " +
        res.data.allocatedSeats.join(", ")
      );

    } catch (error) {

      alert("Invalid booking request");
    }
  };

  return (
    <div className="container">

      <div className="left-panel">

        <SeatMap seats={seats} />

      </div>

      <div className="right-panel">

        <Legend />

        <BookingForm onBook={handleBooking} />

      </div>

    </div>
  );
}

export default App;