'use client';

import { Clock, FileText } from 'lucide-react';

interface SearchStatsProps {
  total: number;
  searchTime: number;
  query: string;
}

export default function SearchStats({ total, searchTime, query }: SearchStatsProps) {
  return (
    <div className="flex items-center gap-6 text-sm text-gray-600">
      <div className="flex items-center gap-2">
        <FileText size={16} />
        <span>
          <strong>{total}</strong> result{total !== 1 ? 's' : ''} for &quot;{query}&quot;
        </span>
      </div>
      <div className="flex items-center gap-2">
        <Clock size={16} />
        <span>{searchTime.toFixed(2)}ms</span>
      </div>
    </div>
  );
}
