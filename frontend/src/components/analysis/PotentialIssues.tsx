import React from 'react';

interface PotentialIssuesProps {
  issues: string[];
}

const PotentialIssues: React.FC<PotentialIssuesProps> = ({ issues }) => {
  if (!issues || issues.length === 0) {
    return <p className="text-gray-600">No potential issues found.</p>;
  }
  return (
    <div className="mb-6">
      <h3 className="text-xl font-semibold mb-4">Potential Issues</h3>
      <ul className="list-disc pl-5">
        {issues.map((issue, index) => (
          <li key={index} className="text-red-600">{issue}</li>
        ))}
      </ul>
    </div>
  );
};

export default PotentialIssues;
