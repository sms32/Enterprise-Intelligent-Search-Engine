'use client';

import { SearchResult } from '@/lib/types';
import { FileText, Calendar, Building2, User, FolderOpen, Eye } from 'lucide-react';
import { useState } from 'react';
import DocumentModal from './DocumentModal';

interface ResultCardProps {
  result: SearchResult;
  rank: number;
  query: string;
}

export default function ResultCard({ result, rank, query }: ResultCardProps) {
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [documentContent, setDocumentContent] = useState<string>('');
  const [isLoading, setIsLoading] = useState(false);

  // Format the document ID for display
  const displayTitle = result.title
    .replace(/_/g, ' ')
    .replace(/doc /g, '')
    .split(' ')
    .map(word => word.charAt(0).toUpperCase() + word.slice(1))
    .join(' ');

  // Format date if available
  const formattedDate = result.metadata?.document_date
    ? new Date(result.metadata.document_date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
      })
    : result.metadata?.created_at
    ? new Date(result.metadata.created_at).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
      })
    : null;

  const handleViewDocument = async () => {
    setIsLoading(true);
    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/document/${result.doc_id}?highlight=${encodeURIComponent(query)}`
      );

      if (!response.ok) {
        throw new Error('Failed to fetch document');
      }

      const data = await response.json();
      setDocumentContent(data.content);
      setIsModalOpen(true);
    } catch (error) {
      console.error('Error fetching document:', error);
      alert('Failed to load document. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <>
      <div className="bg-white border border-gray-200 rounded-lg p-5 hover:shadow-md transition-shadow">
        {/* Header */}
        <div className="flex items-start justify-between gap-4 mb-3">
          <div className="flex-1">
            <div className="flex items-center gap-2 mb-1">
              <FileText size={18} className="text-blue-500" />
              <h3 className="text-lg font-semibold text-gray-900">{displayTitle}</h3>
            </div>

            {/* Metadata badges */}
            <div className="flex flex-wrap items-center gap-2 mt-2">
              {result.metadata?.department && (
                <span className="inline-flex items-center gap-1 px-2 py-1 bg-blue-50 text-blue-700 rounded text-xs font-medium">
                  <Building2 size={12} />
                  {result.metadata.department}
                </span>
              )}
              {result.metadata?.document_type && (
                <span className="inline-flex items-center gap-1 px-2 py-1 bg-green-50 text-green-700 rounded text-xs font-medium">
                  <FolderOpen size={12} />
                  {result.metadata.document_type}
                </span>
              )}
              {result.metadata?.author && (
                <span className="inline-flex items-center gap-1 px-2 py-1 bg-purple-50 text-purple-700 rounded text-xs font-medium">
                  <User size={12} />
                  {result.metadata.author}
                </span>
              )}
              {formattedDate && (
                <span className="inline-flex items-center gap-1 px-2 py-1 bg-gray-50 text-gray-700 rounded text-xs font-medium">
                  <Calendar size={12} />
                  {formattedDate}
                </span>
              )}
            </div>
          </div>

          <div className="flex flex-col items-end gap-1">
            <div className="text-xs font-medium text-gray-500">Rank #{rank}</div>
            <div className="px-2.5 py-1 bg-blue-100 text-blue-700 rounded-full text-sm font-semibold">
              {result.score.toFixed(4)}
            </div>
          </div>
        </div>

        {/* Snippet with highlighting */}
        <div
          className="text-gray-700 leading-relaxed snippet-content mb-4"
          dangerouslySetInnerHTML={{ __html: result.snippet }}
        />

        {/* View Button */}
        <div className="flex justify-end pt-3 border-t border-gray-100">
          <button
            onClick={handleViewDocument}
            disabled={isLoading}
            className="flex items-center gap-2 px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
          >
            <Eye size={16} />
            {isLoading ? 'Loading...' : 'View Full Document'}
          </button>
        </div>
      </div>

      {/* Document Modal */}
      <DocumentModal
        isOpen={isModalOpen}
        onClose={() => setIsModalOpen(false)}
        docId={result.doc_id}
        title={displayTitle}
        content={documentContent}
        metadata={result.metadata}
        query={query}
      />
    </>
  );
}
