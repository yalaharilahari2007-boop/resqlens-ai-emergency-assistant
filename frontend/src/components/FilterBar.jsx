import { Search } from "lucide-react";

function FilterBar({
  searchTerm,
  onSearch,
  urgencyFilter,
  onUrgencyChange,
  statusFilter,
  onStatusChange,
}) {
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

      <select
        value={urgencyFilter}
        onChange={(event) => onUrgencyChange(event.target.value)}
      >
        <option value="ALL">Urgency: All</option>
        <option value="HIGH">Urgency: High</option>
        <option value="MEDIUM">Urgency: Medium</option>
      </select>

      <select
        value={statusFilter}
        onChange={(event) => onStatusChange(event.target.value)}
      >
        <option value="ALL">Status: All</option>
        <option value="Active">Status: Active</option>
        <option value="Rescue in Progress">
          Status: Rescue in Progress
        </option>
      </select>

      <button>Type ▾</button>
    </div>
  );
}

export default FilterBar;