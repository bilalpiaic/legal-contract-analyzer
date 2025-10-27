import React, { useEffect, useState } from 'react';
import { useRouter } from 'next/router';
import Layout from '../../components/layout';
import { getAnalysisResults, initiateAnalysis } from '../../services/analysis';
import KeyTerms from '../../components/analysis/KeyTerms';
import PotentialIssues from '../../components/analysis/PotentialIssues';
import UnusualClauses from '../../components/analysis/UnusualClauses';

interface AnalysisResult {
  keyTerms: string[];
  potentialIssues: string[];
  unusualClauses: string[];
}

const AnalysisPage: React.FC = () => {
  const router = useRouter();
  const { id } = router.query;
  const [analysis, setAnalysis] = useState<any>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (id) {
      const fetchAnalysis = async () => {
        try {
          setLoading(true);
          // For now, we'll just simulate initiating analysis and then getting results
          // In a real app, you'd check if analysis exists first, then initiate if not.
          await initiateAnalysis(id as string);
          const results = await getAnalysisResults(id as string);
          setAnalysis(results);
        } catch (err) {
          setError(`Failed to fetch analysis: ${(err as Error).message}`);
        } finally {
          setLoading(false);
        }
      };
      fetchAnalysis();
    }
  }, [id]);

  if (loading) {
    return (
      <Layout>
        <div className="flex justify-center items-center py-8">
          <p className="text-gray-700">Loading analysis...</p>
        </div>
      </Layout>
    );
  }

  if (error) {
    return (
      <Layout>
        <div className="flex justify-center items-center py-8">
          <p className="text-red-500">Error: {error}</p>
        </div>
      </Layout>
    );
  }

  if (!analysis) {
    return (
      <Layout>
        <div className="flex justify-center items-center py-8">
          <p className="text-gray-700">No analysis found for this document.</p>
        </div>
      </Layout>
    );
  }

  return (
    <Layout>
      <div className="py-8">
        <h2 className="text-3xl font-bold mb-6">Analysis Results for Document {id}</h2>
        <div className="bg-white p-8 rounded-lg shadow-md">
          <KeyTerms terms={analysis.results?.keyTerms || []} />
          <PotentialIssues issues={analysis.results?.potentialIssues || []} />
          <UnusualClauses clauses={analysis.results?.unusualClauses || []} />
        </div>
      </div>
    </Layout>
  );
};

export default AnalysisPage;