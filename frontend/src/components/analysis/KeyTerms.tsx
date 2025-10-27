import React from 'react';

interface KeyTermsProps {
  terms: string[];
}

const KeyTerms: React.FC<KeyTermsProps> = ({ terms }) => {
  if (!terms || terms.length === 0) {
    return <p className="text-gray-600">No key terms found.</p>;
  }
  return (
    <div className="mb-6">
      <h3 className="text-xl font-semibold mb-4">Key Terms</h3>
      <ul className="list-disc pl-5">
        {terms.map((term, index) => (
          <li key={index} className="text-gray-700">{term}</li>
        ))}
      </ul>
    </div>
  );
};

export default KeyTerms;
