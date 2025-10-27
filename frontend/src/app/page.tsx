'use client';

import Layout from '../components/layout';
import DocumentList from '../components/document-list';
import { useRouter } from 'next/navigation'; // Use next/navigation for App Router

const HomePage: React.FC = () => {
  const router = useRouter();

  // Dummy data for now
  const documents = [
    {
      id: '1',
      name: 'Contract_A.pdf',
      type: 'application/pdf',
      size: 1024 * 1024 * 5, // 5MB
      uploadedAt: new Date().toISOString(),
    },
    {
      id: '2',
      name: 'Agreement_B.docx',
      type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
      size: 1024 * 1024 * 2, // 2MB
      uploadedAt: new Date().toISOString(),
    },
  ];

  const handleAnalyze = (documentId: string) => {
    router.push(`/analysis/${documentId}`);
  };

  return (
    <Layout>
      <div className="py-8">
        <h2 className="text-3xl font-bold mb-6">Dashboard</h2>
        <DocumentList documents={documents} onAnalyze={handleAnalyze} />
      </div>
    </Layout>
  );
};

export default HomePage;
