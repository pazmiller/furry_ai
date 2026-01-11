import { useState } from 'react'
import './App.css'
import ImageUploader from './components/ImageUploader'
import ResultDisplay from './components/ResultDisplay'
import type { ApiResponse } from './types'

function App()
{
  const [ result, setResult ] = useState<ApiResponse | null>( null )
  const [ isLoading, setIsLoading ] = useState( false )
  const [ imagePreview, setImagePreview ] = useState<string | null>( null )

  const handleAnalysisComplete = ( analysisResult: ApiResponse ) =>
  {
    setResult( analysisResult )
    setIsLoading( false )
  }

  const handleAnalysisStart = ( previewUrl: string ) =>
  {
    setIsLoading( true )
    setResult( null )
    setImagePreview( previewUrl )
  }

  const handleReset = () =>
  {
    setResult( null )
    setIsLoading( false )
    setImagePreview( null )
  }

  return (
    <div className="min-h-screen retro-grid-bg relative overflow-hidden">
      {/* 背景装饰 */}
      <div className="fixed inset-0 pointer-events-none">
        <div className="absolute top-20 left-10 w-72 h-72 bg-cyan-500/10 rounded-full blur-3xl"></div>
        <div className="absolute bottom-20 right-10 w-96 h-96 bg-slate-500/10 rounded-full blur-3xl"></div>
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-teal-500/5 rounded-full blur-3xl"></div>
      </div>

      {/* Header */}
      <header className="relative z-10 border-b border-cyan-500/20 backdrop-blur-sm">
        <div className="container mx-auto px-4 py-6">
          <div className="flex flex-col items-center text-center">
            <div className="flex items-center gap-3 mb-2">
              <span className="text-3xl">🦊</span>
              <h1 className="retro-title text-3xl md:text-4xl tracking-wider">
                FURSUIT ADVISOR
              </h1>
            </div>
            <p className="text-cyan-400/80 tracking-widest text-sm uppercase">
              // 专业兽装评分与搭配建议系统 //
            </p>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="relative z-10 container mx-auto px-4 py-12">
        <div className="max-w-4xl mx-auto">
          {!result && !isLoading && (
            <div className="text-center mb-12">
              <h2 className="text-4xl md:text-5xl font-bold mb-6">
                <span className="text-white">上传你的</span>
                <span className="retro-title"> 兽装照片</span>
              </h2>
              <p className="text-gray-400 text-lg max-w-2xl mx-auto leading-relaxed">
                利用 <span className="text-cyan-400">AI 神经网络</span> 进行深度分析，
                获取专业评分与个性化搭配建议
              </p>

              {/* 装饰线 */}
              <div className="flex items-center justify-center gap-4 mt-8">
                <div className="h-px w-20 bg-gradient-to-r from-transparent to-cyan-500"></div>
                <div className="w-2 h-2 bg-cyan-500 rotate-45"></div>
                <div className="h-px w-20 bg-gradient-to-l from-transparent to-slate-500"></div>
              </div>
            </div>
          )}

          <ImageUploader
            onAnalysisComplete={handleAnalysisComplete}
            onAnalysisStart={handleAnalysisStart}
            isLoading={isLoading}
          />

          {result && (
            <ResultDisplay
              result={result}
              imagePreview={imagePreview}
              onReset={handleReset}
            />
          )}
        </div>
      </main>

      {/* Footer */}
      <footer className="relative z-10 border-t border-cyan-500/20 mt-auto">
        <div className="container mx-auto px-4 py-6 text-center">
          <div className="flex items-center justify-center gap-2 text-gray-500 text-sm">
            <span className="text-cyan-500">&lt;</span>
            <span>© 2025 Fursuit Advisor</span>
            <span className="text-slate-500">•</span>
            <span>Made with</span>
            <span className="text-cyan-400 animate-pulse">❤</span>
            <span>for the furry community</span>
            <span className="text-cyan-500">/&gt;</span>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default App
