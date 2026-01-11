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
        <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-50 to-blue-100 flex justify-center items-center p-4">
            <div className="w-full max-w-6xl bg-white rounded-xl shadow-lg overflow-hidden">
                <header className="bg-white shadow-sm border-b border-gray-200">
                    <div className="container mx-auto px-4 py-4">
                        <div className="flex items-center justify-center">
                            <div className="flex items-center space-x-3">
                                <div className="w-10 h-10 bg-gradient-to-r from-purple-500 to-pink-500 rounded-lg flex items-center justify-center">
                                    <span className="text-white font-bold text-lg">🐾</span>
                                </div>
                                <div>
                                    <h1 className="text-xl font-bold bg-gradient-to-r from-purple-600 to-pink-600 bg-clip-text text-transparent">
                                        Fursuit Advisor
                                    </h1>
                                    <p className="text-sm text-gray-500">专业兽装评分与搭配建议</p>
                                </div>
                            </div>
                        </div>
                    </div>
                </header>

                <main className="container mx-auto px-4 py-8">
                    <div className="max-w-4xl mx-auto">
                        {!result && !isLoading && (
                            <div className="text-center mb-8">
                                <h1 className="text-4xl md:text-5xl font-bold text-gray-800 mb-4">
                                    兽装评分与搭配建议
                                </h1>
                                <p className="text-lg text-gray-600 mb-8">
                                    上传您的兽装照片，获得专业的评分和个性化搭配建议
                                </p>
                            </div>
                        )}

                        {!result ? (
                            <ImageUploader
                                onAnalysisComplete={handleAnalysisComplete}
                                onAnalysisStart={handleAnalysisStart}
                                isLoading={isLoading}
                            />
                        ) : (
                            <ResultDisplay
                                result={result}
                                imagePreview={imagePreview}
                                onReset={handleReset}
                            />
                        )}
                    </div>
                </main>

                <footer className="bg-gray-800 text-white py-8">
                    <div className="container mx-auto px-4 text-center">
                        <p className="text-gray-400 text-sm">
                            © 2025 Fursuit Advisor. Made with ❤️ for the furry community.
                        </p>
                    </div>
                </footer>
            </div>
        </div>
    )
}

export default App
