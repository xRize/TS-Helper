import { AnalysisResults } from './components/AnalysisResults';
import { ThemeProvider, useTheme } from './context/ThemeContext';

function AppContent() {
  const { dark, toggleDark } = useTheme();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-950 dark:to-blue-950 transition-colors duration-500">
      {/* Theme Toggle Button */}
      <button
        onClick={toggleDark}
        className="fixed top-6 right-6 z-50 p-3 rounded-2xl bg-white/80 dark:bg-gray-800/80 backdrop-blur-md border border-gray-200 dark:border-gray-700 shadow-xl hover:scale-110 active:scale-95 transition-all duration-300 group"
        title={dark ? 'Comută la Mod luminos' : 'Comută la Mod întunecat'}
      >
        <div className="relative w-6 h-6 flex items-center justify-center">
          {dark ? (
            <span className="text-xl group-hover:rotate-12 transition-transform">☀️</span>
          ) : (
            <span className="text-xl group-hover:-rotate-12 transition-transform">🌙</span>
          )}
        </div>
      </button>

      <main className="container mx-auto px-4 py-8">
        <AnalysisResults />
      </main>
    </div>
  );
}

export default function App() {
  return (
    <ThemeProvider>
      <AppContent />
    </ThemeProvider>
  );
}
