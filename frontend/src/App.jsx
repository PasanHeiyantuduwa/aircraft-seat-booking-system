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

    const res = await api.post("/book", form);

    setSeats(res.data.updatedSeats);

    alert(
      "Allocated Seats: " +
      res.data.allocatedSeats.join(", ")
    );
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