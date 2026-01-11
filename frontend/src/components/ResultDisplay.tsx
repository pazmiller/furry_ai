import type { ApiResponse } from '../types';

interface ResultDisplayProps
{
    result: ApiResponse;
    imagePreview: string | null;
    onReset: () => void;
}

const ResultDisplay = ( { result, imagePreview, onReset }: ResultDisplayProps ) =>
{
    const { analysis, suggestions } = result;

    // 根据分数返回对应的颜色
    const getScoreColor = ( score: number ) =>
    {
        if ( score >= 8 ) return 'text-cyan-400';
        if ( score >= 6 ) return 'text-yellow-400';
        return 'text-red-400';
    };

    // 根据分数返回光晕颜色
    const getGlowColor = ( score: number ) =>
    {
        if ( score >= 8 ) return 'shadow-cyan-500/50';
        if ( score >= 6 ) return 'shadow-yellow-500/50';
        return 'shadow-red-500/50';
    };

    return (
        <div className="max-w-4xl mx-auto space-y-8">
            {/* 重新上传按钮 */}
            <div className="text-center">
                <button
                    onClick={onReset}
                    className="neon-button py-3 px-8 rounded-lg"
                >
                    重新分析
                </button>
            </div>

            {analysis.fursuit_or_not === "不是" && (
                <div className="retro-card border-red-500/50 p-6 text-center">
                    <p className="text-red-400 text-xl font-bold flex items-center justify-center gap-3">
                        <span className="text-3xl">🤔</span>
                        <span>[ 检测失败 ] 这似乎不是兽装照片</span>
                    </p>
                </div>
            )}

            {/* 主要内容区域 */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                {/* 左侧：图片展示 */}
                {imagePreview && (
                    <div className="retro-card p-6">
                        <h2 className="text-xl font-bold mb-4 text-center text-cyan-400 tracking-wider">
                            [ 分析图像 ]
                        </h2>
                        <div className="flex justify-center">
                            <div className="image-frame rounded-lg p-1">
                                <img
                                    src={imagePreview}
                                    alt="Fursuit Analysis"
                                    className="object-contain rounded-lg bg-black/50"
                                    style={{
                                        width: '300px',
                                        height: '300px',
                                        maxWidth: '300px',
                                        maxHeight: '300px'
                                    }}
                                />
                            </div>
                        </div>

                        {/* 类型标签 */}
                        <div className="mt-4 text-center">
                            <span className="inline-block px-4 py-2 rounded-full border border-teal-500/50 text-teal-400 text-sm">
                                风格: {analysis.fursuit_category}
                            </span>
                        </div>
                    </div>
                )}

                {/* 右侧：评分结果 */}
                <div className="retro-card p-6">
                    <h2 className="text-xl font-bold mb-6 text-center text-cyan-400 tracking-wider">
                        [ 分析报告 ]
                    </h2>

                    {/* 总分展示 */}
                    <div className="text-center mb-8">
                        <div className={`inline-block p-6 rounded-full bg-gray-900/50 border-2 border-cyan-500/30 shadow-lg ${getGlowColor( analysis.overall_score )}`}>
                            <div className="text-sm text-gray-400 uppercase tracking-wider mb-1">总体评分</div>
                            <div className={`text-5xl font-bold ${getScoreColor( analysis.overall_score )}`} style={{ fontFamily: 'Orbitron, sans-serif' }}>
                                {analysis.overall_score}
                            </div>
                            <div className="text-gray-500 text-sm">/10</div>
                        </div>
                    </div>

                    {/* 详细评分网格 */}
                    {analysis.detailed_scores && (
                        <div className="grid grid-cols-2 gap-3 mb-6">
                            {Object.entries( analysis.detailed_scores ).map( ( [ key, value ] ) => (
                                <div key={key} className="bg-gray-900/30 rounded-lg p-3 border border-gray-700/50">
                                    <div className="text-xs text-gray-500 uppercase tracking-wide mb-1">
                                        {key === 'color_combination' && '色彩搭配'}
                                        {key === 'image_composition' && '构图'}
                                        {key === 'style_consistency' && '风格一致'}
                                        {key === 'design' && '设计创意'}
                                    </div>
                                    <div className={`text-xl font-bold ${getScoreColor( value as number )}`}>
                                        {value as number}
                                    </div>
                                </div>
                            ) )}
                        </div>
                    )}

                    {/* 专家评价 */}
                    <div className="border-t border-gray-700/50 pt-4">
                        <h3 className="text-slate-400 font-semibold mb-2 flex items-center gap-2">
                            <span>◈</span> 专家评价
                        </h3>
                        <p className="text-gray-300 text-sm leading-relaxed">{suggestions.score_feedback}</p>
                    </div>
                </div>
            </div>

            {/* 改进建议区域 */}
            <div className="retro-card p-6">
                <h2 className="text-xl font-bold mb-6 text-cyan-400 tracking-wider flex items-center gap-3">
                    <span className="text-2xl">💡</span>
                    [ 优化建议 ]
                </h2>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {suggestions.improvement_tips.map( ( tip, index ) => (
                        <div
                            key={index}
                            className="bg-gray-900/30 rounded-lg p-4 border-l-2 border-cyan-500/50 hover:border-cyan-400 transition-colors"
                        >
                            <div className="flex items-start gap-3">
                                <span className="text-cyan-500 mt-1">▸</span>
                                <p className="text-gray-300 text-sm">{tip}</p>
                            </div>
                        </div>
                    ) )}
                </div>
            </div>

            {/* 风格指南 */}
            <div className="retro-card p-6">
                <h2 className="text-xl font-bold mb-4 text-teal-400 tracking-wider flex items-center gap-3">
                    <span className="text-2xl">🎨</span>
                    [ 风格指南 - {analysis.fursuit_category} ]
                </h2>
                <p className="text-gray-300 leading-relaxed">{suggestions.style_guide.description}</p>
            </div>
        </div>
    );
};


export default ResultDisplay;
