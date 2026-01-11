export interface AnalysisResult
{
    overall_score: number;
    fursuit_or_not: string;
    detailed_scores: {
        color_combination: number;
        image_composition: number;
        style_consistency: number;
        design: number;
    };
    color_palette: number[][];
    fursuit_category: 'cute' | 'cool' | 'elegant' | 'playful';
    recommendations: string[];
}

export interface Suggestions
{
    accessories: {
        head: string[];
        body: string[];
        legs: string[];
        tail: string[];
    };
    colors: {
        current_colors: string[];
        recommended_colors: string[];
        harmony_tips: string[];
    };
    score_feedback: string;
    improvement_tips: string[];
    style_guide: {
        description: string;
        key_elements: string[];
        color_palette: string[];
        avoid: string[];
    };
}

export interface ApiResponse
{
    success: boolean;
    analysis: AnalysisResult;
    suggestions: Suggestions;
    error?: string;
}
