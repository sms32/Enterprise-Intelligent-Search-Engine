'use client';

import { X, Download, Copy, CheckCircle, FileText, Calendar, User, Building2, Tag } from 'lucide-react';
import { useState, useEffect } from 'react';

interface DocumentModalProps {
  isOpen: boolean;
  onClose: () => void;
  docId: string;
  title: string;
  content: string;
  metadata?: any;
  query?: string;
}

export default function DocumentModal({
  isOpen,
  onClose,
  docId,
  title,
  content,
  metadata,
  query,
}: DocumentModalProps) {
  const [copied, setCopied] = useState(false);
  const [isClosing, setIsClosing] = useState(false);

  // Handle ESC key to close modal
  useEffect(() => {
    const handleEscape = (e: KeyboardEvent) => {
      if (e.key === 'Escape' && isOpen) {
        handleClose();
      }
    };

    document.addEventListener('keydown', handleEscape);
    return () => document.removeEventListener('keydown', handleEscape);
  }, [isOpen]);

  // Prevent body scroll when modal is open
  useEffect(() => {
    if (isOpen) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = 'unset';
    }

    return () => {
      document.body.style.overflow = 'unset';
    };
  }, [isOpen]);

  const handleClose = () => {
    setIsClosing(true);
    setTimeout(() => {
      setIsClosing(false);
      onClose();
    }, 200);
  };

  const handleCopy = async () => {
    try {
      // Remove HTML tags and convert <br> to newlines
      const plainText = content
        .replace(/<br\s*\/?>/gi, '\n')
        .replace(/<[^>]*>/g, '');
      
      await navigator.clipboard.writeText(plainText);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch (err) {
      console.error('Failed to copy:', err);
    }
  };

  const handleDownload = () => {
    const plainText = content
      .replace(/<br\s*\/?>/gi, '\n')
      .replace(/<[^>]*>/g, '');
    
    const element = document.createElement('a');
    const file = new Blob([plainText], { type: 'text/plain' });
    element.href = URL.createObjectURL(file);
    element.download = `${title.replace(/[^a-z0-9]/gi, '_')}.txt`;
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
    URL.revokeObjectURL(element.href);
  };

  if (!isOpen) return null;

  const wordCount = content.replace(/<[^>]*>/g, '').split(/\s+/).filter(w => w.length > 0).length;
  const readingTime = Math.ceil(wordCount / 200);

  return (
    <>
      {/* Backdrop */}
      <div
        className={`fixed inset-0 bg-black bg-opacity-50 z-40 modal-backdrop ${
          isClosing ? 'animate-fadeOut' : 'animate-backdrop'
        }`}
        onClick={handleClose}
        aria-hidden="true"
      />

      {/* Modal */}
      <div 
        className={`fixed inset-4 md:inset-8 lg:inset-16 bg-white rounded-2xl z-50 flex flex-col overflow-hidden modal-shadow ${
          isClosing ? 'modal-close' : 'animate-slideUp'
        }`}
        role="dialog"
        aria-modal="true"
        aria-labelledby="modal-title"
      >
        {/* Header */}
        <div className="bg-gradient-to-r from-blue-50 via-indigo-50 to-purple-50 gradient-animated p-6 border-b border-gray-200">
          <div className="flex items-start justify-between">
            <div className="flex-1">
              <div className="flex items-center gap-3 mb-3">
                <div className="p-2 bg-white rounded-lg shadow-sm">
                  <FileText size={24} className="text-blue-600" />
                </div>
                <h2 id="modal-title" className="text-2xl font-bold text-gray-900">
                  {title}
                </h2>
              </div>

              {/* Metadata badges */}
              <div className="flex flex-wrap items-center gap-2 mb-3">
                {metadata?.file_type && (
                  <span className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-white border border-gray-200 text-gray-700 rounded-lg text-xs font-medium shadow-sm">
                    <FileText size={12} />
                    {metadata.file_type.toUpperCase()}
                  </span>
                )}

                {metadata?.department && (
                  <span className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-blue-100 border border-blue-200 text-blue-700 rounded-lg text-xs font-medium">
                    <Building2 size={12} />
                    {metadata.department}
                  </span>
                )}

                {metadata?.document_type && (
                  <span className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-green-100 border border-green-200 text-green-700 rounded-lg text-xs font-medium">
                    <Tag size={12} />
                    {metadata.document_type}
                  </span>
                )}

                {metadata?.author && (
                  <span className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-purple-100 border border-purple-200 text-purple-700 rounded-lg text-xs font-medium">
                    <User size={12} />
                    {metadata.author}
                  </span>
                )}

                {metadata?.document_date && (
                  <span className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-orange-100 border border-orange-200 text-orange-700 rounded-lg text-xs font-medium">
                    <Calendar size={12} />
                    {new Date(metadata.document_date).toLocaleDateString('en-US', {
                      year: 'numeric',
                      month: 'short',
                      day: 'numeric'
                    })}
                  </span>
                )}
              </div>

              {/* Document stats */}
              <div className="flex items-center gap-4 text-sm text-gray-600">
                <span className="flex items-center gap-1">
                  📝 <strong className="text-gray-900">{wordCount.toLocaleString()}</strong> words
                </span>
                <span className="flex items-center gap-1">
                  ⏱️ <strong className="text-gray-900">{readingTime}</strong> min read
                </span>
                <span className="flex items-center gap-1 font-mono text-xs bg-white px-2 py-1 rounded border border-gray-200">
                  ID: {docId}
                </span>
              </div>
            </div>

            <button
              onClick={handleClose}
              className="p-2 hover:bg-white hover:bg-opacity-80 rounded-lg transition-all ml-4 group"
              title="Close (ESC)"
              aria-label="Close modal"
            >
              <X size={24} className="text-gray-600 group-hover:text-gray-900" />
            </button>
          </div>
        </div>

        {/* Content */}
        <div className="flex-1 overflow-y-auto custom-scrollbar bg-gradient-to-b from-gray-50 to-white">
          <div className="max-w-4xl mx-auto p-8">
            <div className="bg-white rounded-xl shadow-sm p-8 border border-gray-200">
              {query && (
                <div className="mb-6 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
                  <p className="text-sm text-yellow-800 flex items-center gap-2">
                    <span className="w-3 h-3 bg-yellow-400 rounded-sm"></span>
                    Search terms highlighted from query: <code className="font-mono font-semibold">"{query}"</code>
                  </p>
                </div>
              )}

              <div
                className="document-content prose prose-sm max-w-none"
                dangerouslySetInnerHTML={{
                  __html: content.replace(/\n/g, '<br />'),
                }}
              />
            </div>
          </div>
        </div>

        {/* Footer with Actions */}
        <div className="bg-white border-t border-gray-200 p-4 shadow-lg">
          <div className="max-w-4xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-3">
            <div className="text-sm text-gray-600">
              <span className="hidden sm:inline">Press ESC to close</span>
            </div>

            <div className="flex flex-wrap gap-3 justify-center sm:justify-end">
              <button
                onClick={handleCopy}
                className={`flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-all btn-hover-lift ${
                  copied
                    ? 'bg-green-100 text-green-700 border-2 border-green-300'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200 border-2 border-gray-300'
                }`}
                aria-label={copied ? 'Text copied' : 'Copy text'}
              >
                {copied ? (
                  <>
                    <CheckCircle size={18} />
                    Copied!
                  </>
                ) : (
                  <>
                    <Copy size={18} />
                    Copy Text
                  </>
                )}
              </button>

              <button
                onClick={handleDownload}
                className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 font-medium shadow-sm btn-hover-lift"
                aria-label="Download document"
              >
                <Download size={18} />
                Download
              </button>

              <button
                onClick={handleClose}
                className="flex items-center gap-2 px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700 font-medium btn-hover-lift"
                aria-label="Close modal"
              >
                Close
              </button>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}