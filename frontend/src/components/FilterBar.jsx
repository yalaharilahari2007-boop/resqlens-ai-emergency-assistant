import { Search } from "lucide-react";

function FilterBar() {
  return (
    <div className="filters">
      <div className="search-box">
        <Search size={18} />
        <input
          type="text"
          placeholder="Search incidents..."
        />
      </div>

      <button>Urgency ▾</button>
      <button>Status ▾</button>
      <button>Type ▾</button>
    </div>
  );
}

export default FilterBar;