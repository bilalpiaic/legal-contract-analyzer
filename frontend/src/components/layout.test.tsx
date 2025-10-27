import { render, screen } from '@testing-library/react';
import Layout from './layout';

describe('Layout', () => {
  it('renders children correctly', () => {
    render(<Layout><div>Test Child</div></Layout>);
    expect(screen.getByText('Test Child')).toBeInTheDocument();
  });

  it('renders header and footer', () => {
    render(<Layout><div>Test Child</div></Layout>);
    expect(screen.getByText('Legal Contract Analyzer')).toBeInTheDocument();
    expect(screen.getByText('© 2025 Legal Contract Analyzer')).toBeInTheDocument();
  });
});
