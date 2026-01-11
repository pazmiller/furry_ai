import axios from 'axios';
import type { ApiResponse } from '../types';

const API_BASE_URL = 'http://localhost:5000';

const api = axios.create( {
    baseURL: API_BASE_URL,
    timeout: 30000,
} );

export const analyzeImage = async ( file: File ): Promise<ApiResponse> =>
{
    const formData = new FormData();
    formData.append( 'image', file );

    console.log( '🚀 开始分析图片...' );
    console.log( '文件信息:', {
        name: file.name,
        size: file.size,
        type: file.type
    } );
    console.log( '请求URL:', `${API_BASE_URL}/api/analyze` );

    try
    {
        const response = await api.post( '/api/analyze', formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
            timeout: 120000, // 120秒超时
        } );

        console.log( '✅ 请求成功!' );
        console.log( '响应状态:', response.status );
        console.log( '响应数据:', response.data );

        return response.data;
    } catch ( error )
    {
        console.error( '❌ 请求失败!' );

        if ( axios.isAxiosError( error ) )
        {
            console.error( 'Axios错误详情:', {
                message: error.message,
                code: error.code,
                status: error.response?.status,
                statusText: error.response?.statusText,
                data: error.response?.data,
                url: error.config?.url
            } );

            // 更详细的错误信息
            if ( error.response )
            {
                // 服务器返回了错误响应
                const errorMsg = error.response.data?.error || `服务器错误 (${error.response.status})`;
                throw new Error( errorMsg );
            } else if ( error.request )
            {
                // 请求发送了但没有收到响应
                console.error( '网络请求失败:', error.request );
                throw new Error( '无法连接到服务器，请检查后端是否正在运行' );
            } else
            {
                // 请求配置出错
                throw new Error( `请求配置错误: ${error.message}` );
            }
        }

        console.error( '未知错误:', error );
        throw new Error( '未知错误，请稍后重试' );
    }
};

export const checkHealth = async () =>
{
    try
    {
        const response = await api.get( '/api/health' );
        return response.data;
    } catch ( error )
    {
        throw new Error( '服务器连接失败' );
    }
};
