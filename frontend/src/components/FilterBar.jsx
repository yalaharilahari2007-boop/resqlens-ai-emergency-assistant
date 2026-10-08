import { Search } from "lucide-react";

function FilterBar({ searchTerm, onSearch }) {
  return (
    <div className="filters">
      <div className="search-box">
        <Search size={18} />

        <input
          type="text"
          placeholder="Search incidents..."
          value={searchTerm}
          onChange={(event) => onSearch(event.target.value)}
        />
      </div>

      <button>Urgency ▾</button>
      <button>Status ▾</button>
      <button>Type ▾</button>
    </div>
  );
}

export default FilterBar;