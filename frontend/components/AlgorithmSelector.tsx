'use client';

import { Algorithm } from '@/lib/types';

interface AlgorithmSelectorProps {
  selected: Algorithm;
  onChange: (algorithm: Algorithm) => void;
}

const algorithms = [
  { 
    value: 'fusion' as Algorithm, 
    label: '🔥 Fusion', 
    description: 'Combines all 3 algorithms' 
  },
  { 
    value: 'bm25' as Algorithm, 
    label: 'BM25', 
    description: 'Best Match 25' 
  },
  { 
    value: 'tfidf' as Algorithm, 
    label: 'TF-IDF', 
    description: 'TF × IDF weighting' 
  },
  { 
    value: 'simple' as Algorithm, 
    label: 'Simple', 
    description: 'Term frequency' 
  },
];

export default function AlgorithmSelector({ selected, onChange }: AlgorithmSelectorProps) {
  return (
    <div className="flex gap-3 flex-wrap">
      {algorithms.map((algo) => (
        <button
          key={algo.value}
          onClick={() => onChange(algo.value)}
          className={`px-4 py-2 rounded-lg border-2 transition-all ${
            selected === algo.value
              ? 'border-blue-500 bg-blue-50 text-blue-700'
              : 'border-gray-300 bg-white text-gray-700 hover:border-gray-400'
          }`}
        >
          <div className="font-semibold">{algo.label}</div>
          <div className="text-xs opacity-75">{algo.description}</div>
        </button>
      ))}
    </div>
  );
}
