import React from 'react';

interface UnusualClausesProps {
  clauses: string[];
}

const UnusualClauses: React.FC<UnusualClausesProps> = ({ clauses }) => {
  if (!clauses || clauses.length === 0) {
    return <p className="text-gray-600">No unusual clauses found.</p>;
  }
  return (
    <div className="mb-6">
      <h3 className="text-xl font-semibold mb-4">Unusual Clauses</h3>
      <ul className="list-disc pl-5">
        {clauses.map((clause, index) => (
          <li key={index} className="text-orange-600">{clause}</li>
        ))}
      </ul>
    </div>
  );
};

export default UnusualClauses;
