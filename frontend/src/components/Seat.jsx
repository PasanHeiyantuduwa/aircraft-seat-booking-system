function Seat({ seat }) {

  let color = "#60a5fa";

  if (seat.type === "BUSINESS") {
    color = "#1e3a8a";
  }

  if (seat.type === "EXTRA") {
    color = "#4f46e5";
  }

  if (seat.type === "MATURE") {
    color = "#c026d3";
  }

  if (seat.broken) {
    color = "#ef4444";
  }

  if (seat.occupied) {
    color = "#6b7280";
  }

  return (
    <div
      className="seat"
      style={{
        background: color
      }}
    />
  );
}

export default Seat;