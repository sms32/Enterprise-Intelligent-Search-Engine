'use client';

import { FilterOptions, SearchFilters } from '@/lib/types';
import { X, Filter } from 'lucide-react';
import { useState } from 'react';

interface FilterPanelProps {
  filterOptions: FilterOptions;
  activeFilters: SearchFilters;
  onChange: (filters: SearchFilters) => void;
}

export default function FilterPanel({ filterOptions, activeFilters, onChange }: FilterPanelProps) {
  const [isExpanded, setIsExpanded] = useState(false);

  const handleDepartmentToggle = (dept: string) => {
    const current = activeFilters.departments || [];
    const updated = current.includes(dept)
      ? current.filter(d => d !== dept)
      : [...current, dept];
    
    onChange({ ...activeFilters, departments: updated.length > 0 ? updated : undefined });
  };

  const handleDocTypeToggle = (type: string) => {
    const current = activeFilters.document_types || [];
    const updated = current.includes(type)
      ? current.filter(t => t !== type)
      : [...current, type];
    
    onChange({ ...activeFilters, document_types: updated.length > 0 ? updated : undefined });
  };

  const handleAuthorToggle = (author: string) => {
    const current = activeFilters.authors || [];
    const updated = current.includes(author)
      ? current.filter(a => a !== author)
      : [...current, author];
    
    onChange({ ...activeFilters, authors: updated.length > 0 ? updated : undefined });
  };

  const handleDateFromChange = (date: string) => {
    onChange({ ...activeFilters, date_from: date || undefined });
  };

  const handleDateToChange = (date: string) => {
    onChange({ ...activeFilters, date_to: date || undefined });
  };

  const clearAllFilters = () => {
    onChange({});
  };

  const hasActiveFilters = 
    (activeFilters.departments?.length || 0) > 0 ||
    (activeFilters.document_types?.length || 0) > 0 ||
    (activeFilters.authors?.length || 0) > 0 ||
    activeFilters.date_from ||
    activeFilters.date_to;

  return (
    <div className="bg-white border border-gray-200 rounded-lg shadow-sm">
      {/* Header */}
      <div className="flex items-center justify-between p-4 border-b border-gray-200">
        <div className="flex items-center gap-2">
          <Filter size={20} className="text-blue-500" />
          <h3 className="font-semibold text-gray-900">Filters</h3>
          {hasActiveFilters && (
            <span className="px-2 py-0.5 bg-blue-100 text-blue-700 text-xs rounded-full font-medium">
              Active
            </span>
          )}
        </div>
        <div className="flex items-center gap-2">
          {hasActiveFilters && (
            <button
              onClick={clearAllFilters}
              className="text-sm text-red-600 hover:text-red-700 font-medium"
            >
              Clear all
            </button>
          )}
          <button
            onClick={() => setIsExpanded(!isExpanded)}
            className="text-sm text-blue-600 hover:text-blue-700 font-medium"
          >
            {isExpanded ? 'Collapse' : 'Expand'}
          </button>
        </div>
      </div>

      {/* Filter Content */}
      {isExpanded && (
        <div className="p-4 space-y-6">
          {/* Department Filter */}
          <div>
            <h4 className="font-medium text-gray-700 mb-2 text-sm">Department</h4>
            <div className="space-y-2">
              {filterOptions.departments.map(dept => (
                <label key={dept} className="flex items-center gap-2 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={activeFilters.departments?.includes(dept) || false}
                    onChange={() => handleDepartmentToggle(dept)}
                    className="w-4 h-4 text-blue-600 rounded border-gray-300 focus:ring-blue-500"
                  />
                  <span className="text-sm text-gray-700">{dept}</span>
                </label>
              ))}
            </div>
          </div>

          {/* Document Type Filter */}
          <div>
            <h4 className="font-medium text-gray-700 mb-2 text-sm">Document Type</h4>
            <div className="space-y-2">
              {filterOptions.document_types.map(type => (
                <label key={type} className="flex items-center gap-2 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={activeFilters.document_types?.includes(type) || false}
                    onChange={() => handleDocTypeToggle(type)}
                    className="w-4 h-4 text-blue-600 rounded border-gray-300 focus:ring-blue-500"
                  />
                  <span className="text-sm text-gray-700">{type}</span>
                </label>
              ))}
            </div>
          </div>

          {/* Date Range Filter */}
          <div>
            <h4 className="font-medium text-gray-700 mb-2 text-sm">Date Range</h4>
            <div className="space-y-2">
              <div>
                <label className="text-xs text-gray-600">From:</label>
                <input
                  type="date"
                  value={activeFilters.date_from || ''}
                  onChange={(e) => handleDateFromChange(e.target.value)}
                  min={filterOptions.date_range.min || undefined}
                  max={filterOptions.date_range.max || undefined}
                  className="w-full px-3 py-1.5 text-sm border border-gray-300 rounded focus:border-blue-500 focus:outline-none"
                />
              </div>
              <div>
                <label className="text-xs text-gray-600">To:</label>
                <input
                  type="date"
                  value={activeFilters.date_to || ''}
                  onChange={(e) => handleDateToChange(e.target.value)}
                  min={filterOptions.date_range.min || undefined}
                  max={filterOptions.date_range.max || undefined}
                  className="w-full px-3 py-1.5 text-sm border border-gray-300 rounded focus:border-blue-500 focus:outline-none"
                />
              </div>
            </div>
          </div>

          {/* Author Filter */}
          {filterOptions.authors.length > 0 && (
            <div>
              <h4 className="font-medium text-gray-700 mb-2 text-sm">Author</h4>
              <div className="max-h-40 overflow-y-auto space-y-2 pr-2">
                {filterOptions.authors.map(author => (
                  <label key={author} className="flex items-center gap-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={activeFilters.authors?.includes(author) || false}
                      onChange={() => handleAuthorToggle(author)}
                      className="w-4 h-4 text-blue-600 rounded border-gray-300 focus:ring-blue-500"
                    />
                    <span className="text-sm text-gray-700">{author}</span>
                  </label>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
