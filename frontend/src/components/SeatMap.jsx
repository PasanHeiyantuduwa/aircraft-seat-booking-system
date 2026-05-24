import Seat from "./Seat";

function SeatMap({ seats }) {

  const rows = [];

  for (let i = 1; i <= 30; i++) {

    const rowSeats = seats.filter(s => s.row === i);

    rows.push({
      number: i,
      left: rowSeats.slice(0, 3),
      right: rowSeats.slice(3, 6)
    });
  }

  return (
    <div className="plane">

      <div className="labels">

        <div className="left">
          <div className="label-box">A</div>
          <div className="label-box">B</div>
          <div className="label-box">C</div>
        </div>

        <div className="row-number"></div>

        <div className="right">
          <div className="label-box">D</div>
          <div className="label-box">E</div>
          <div className="label-box">F</div>
        </div>

      </div>

      {rows.map(row => (

        <div className="seat-row" key={row.number}>

          <div className="left">
            {row.left.map(seat => (
              <Seat key={seat.id} seat={seat} />
            ))}
          </div>

          <div className="row-number">
            {row.number}
          </div>

          <div className="right">
            {row.right.map(seat => (
              <Seat key={seat.id} seat={seat} />
            ))}
          </div>

        </div>
      ))}

    </div>
  );
}

export default SeatMap;