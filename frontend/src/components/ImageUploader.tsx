import { useState, useCallback } from 'react';
import { analyzeImage } from '../services/api';

interface ImageUploaderProps
{
    onAnalysisComplete: ( result: any ) => void;
    onAnalysisStart: ( previewUrl: string ) => void;
    isLoading: boolean;
}

const ImageUploader = ( { onAnalysisComplete, onAnalysisStart, isLoading }: ImageUploaderProps ) =>
{
    const [ error, setError ] = useState<string | null>( null );
    const [ preview, setPreview ] = useState<string | null>( null );
    const [ isDragActive, setIsDragActive ] = useState( false );
    const [ loadingMessage, setLoadingMessage ] = useState( '' );

    const handleFileSelect = useCallback( async ( file: File ) =>
    {
        if ( !file ) return;

        // 验证文件类型
        if ( !file.type.startsWith( 'image/' ) )
        {
            setError( '请上传图片文件' );
            return;
        }

        // 验证文件大小 (16MB)
        if ( file.size > 16 * 1024 * 1024 )
        {
            setError( '文件大小不能超过16MB' );
            return;
        }

        // 创建预览
        const reader = new FileReader();
        reader.onload = ( e ) =>
        {
            const previewUrl = e.target?.result as string;
            setPreview( previewUrl );
            onAnalysisStart( previewUrl );
        };
        reader.readAsDataURL( file );

        setError( null );

        // 真实API调用
        try
        {
            const result = await analyzeImage( file );
            onAnalysisComplete( result );
        } catch ( error )
        {
            console.error( '分析失败:', error );
            setError( error instanceof Error ? error.message : '分析失败，请稍后重试' );
        }
    }, [ onAnalysisComplete, onAnalysisStart ] );

    const handleFileChange = async ( event: React.ChangeEvent<HTMLInputElement> ) =>
    {
        const file = event.target.files?.[ 0 ];
        if ( !file ) return;

        try
        {
            setError( null );
            setLoadingMessage( '正在上传图片...' );

            const previewUrl = URL.createObjectURL( file );
            onAnalysisStart( previewUrl );

            setLoadingMessage( '兽装AI正在分析中...' );
            const result = await analyzeImage( file );

            setLoadingMessage( '' );
            onAnalysisComplete( result );
        }
        catch ( error )
        {
            setLoadingMessage( error instanceof Error ? error.message : '分析失败，请稍后重试' );
        }
    };

    const handleDragOver = ( event: React.DragEvent ) =>
    {
        event.preventDefault();
        setIsDragActive( true );
    };

    const handleDragLeave = ( event: React.DragEvent ) =>
    {
        event.preventDefault();
        setIsDragActive( false );
    };

    const handleDrop = ( event: React.DragEvent ) =>
    {
        event.preventDefault();
        setIsDragActive( false );

        const file = event.dataTransfer.files[ 0 ];
        if ( file )
        {
            handleFileSelect( file );
        }
    };

    const resetUploader = () =>
    {
        setPreview( null );
        setError( null );
    };

    return (
        <div className="max-w-2xl mx-auto">
            {!preview && !isLoading && (
                <div
                    onDragOver={handleDragOver}
                    onDragLeave={handleDragLeave}
                    onDrop={handleDrop}
                    className={`
                      drop-zone rounded-xl p-10 text-center cursor-pointer transition-all duration-300
                      ${isDragActive ? 'active scale-105' : ''}
                      ${isLoading ? 'pointer-events-none opacity-50' : ''}
                    `}
                >
                    <input
                        type="file"
                        accept="image/*"
                        onChange={handleFileChange}
                        className="hidden"
                        id="file-input"
                        disabled={isLoading}
                    />

                    <div className="flex flex-col items-center space-y-6">
                        {/* 图标容器 */}
                        <div className="relative">
                            <div className="w-24 h-24 rounded-full bg-gradient-to-br from-cyan-500/20 to-slate-500/20 flex items-center justify-center pulse-neon">
                                <span className="text-5xl">
                                    {isDragActive ? '⬆️' : '🖼️'}
                                </span>
                            </div>
                            {/* 装饰圆环 */}
                            <div className="absolute inset-0 rounded-full border-2 border-cyan-500/30 animate-ping"></div>
                        </div>

                        <div>
                            <h3 className="text-2xl font-bold text-white mb-3 tracking-wide">
                                {isDragActive ? (
                                    <span className="text-cyan-400">[ 松开上传 ]</span>
                                ) : (
                                    <>上传<span className="text-cyan-400">兽装</span>照片</>
                                )}
                            </h3>
                            <p className="text-gray-400 mb-6">
                                拖拽图片到此处，或点击选择文件
                            </p>

                            <label
                                htmlFor="file-input"
                                className="neon-button py-4 px-8 rounded-lg inline-block cursor-pointer"
                            >
                                选择文件
                            </label>

                            <p className="text-gray-500 text-sm mt-6 flex items-center justify-center gap-2">
                                <span className="text-cyan-500">◈</span>
                                支持 PNG, JPG, JPEG, GIF 格式，最大 16MB
                                <span className="text-slate-500">◈</span>
                            </p>
                        </div>
                    </div>
                </div>
            )}

            {preview && !isLoading && (
                <div className="retro-card p-8">
                    <div className="text-center">
                        <div className="relative inline-block image-frame rounded-lg p-1">
                            <img
                                src={preview}
                                alt="Preview"
                                className="object-contain rounded-lg bg-black/50"
                                style={{
                                    width: '320px',
                                    height: '320px',
                                    maxWidth: '320px',
                                    maxHeight: '320px'
                                }}
                            />
                        </div>
                        <button
                            onClick={resetUploader}
                            className="mt-6 px-6 py-3 rounded-lg border border-gray-600 text-gray-300 hover:border-cyan-500 hover:text-cyan-400 transition-all duration-300"
                        >
                            重新上传
                        </button>
                    </div>
                </div>
            )}

            {isLoading && (
                <div className="retro-card p-10 text-center">
                    <div className="flex flex-col items-center space-y-6">
                        {/* 赛博加载动画 */}
                        <div className="cyber-loader"></div>

                        <div>
                            <h3 className="text-2xl font-bold text-white mb-3">
                                <span className="text-cyan-400">[</span>
                                AI 分析中
                                <span className="text-slate-400">]</span>
                            </h3>
                            <p className="text-gray-400">
                                神经网络正在处理图像数据...
                            </p>
                        </div>

                        {/* 进度条装饰 */}
                        <div className="w-full max-w-xs h-1 bg-gray-800 rounded overflow-hidden">
                            <div className="h-full bg-gradient-to-r from-cyan-500 via-teal-500 to-cyan-500 animate-pulse"
                                style={{ animation: 'gradientShift 1.5s ease infinite, pulse 1s ease-in-out infinite' }}></div>
                        </div>
                    </div>

                    {preview && (
                        <div className="mt-8">
                            <div className="relative inline-block image-frame rounded-lg p-1 opacity-60">
                                <img
                                    src={preview}
                                    alt="Analyzing"
                                    className="object-contain rounded-lg bg-black/50"
                                    style={{
                                        width: '280px',
                                        height: '280px',
                                        maxWidth: '280px',
                                        maxHeight: '280px'
                                    }}
                                />
                                {/* 扫描线效果 */}
                                <div className="absolute inset-0 scanlines rounded-lg"></div>
                            </div>
                        </div>
                    )}
                </div>
            )}

            {error && (
                <div className="mt-6 p-5 retro-card border-red-500/50">
                    <p className="text-red-400 text-center flex items-center justify-center gap-2">
                        <span>⚠️</span>
                        {error}
                    </p>
                    <button
                        onClick={resetUploader}
                        className="mt-3 mx-auto block text-cyan-400 hover:text-cyan-300 transition-colors"
                    >
                        [ 重新尝试 ]
                    </button>
                </div>
            )}
        </div>
    );
};

export default ImageUploader;
