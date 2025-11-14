"""
市场行情服务
"""
import httpx
import asyncio
from typing import Dict, Any
from urllib.parse import urlencode
import logging
from app.core.cache import cache_manager

logger = logging.getLogger(__name__)


class MarketService:
    """市场数据服务类"""

    BASE_URL = "https://www.ebaiyin.com/Ajax/GetMarketKLineList"

    @staticmethod
    async def _fetch_single_kline(name: str, type: int, spell: str) -> Any:
        """
        获取单个类型的K线数据

        Args:
            name: 商品名称
            type: 类型 (1=日线, 2=周线, 3=月线)
            spell: 拼音

        Returns:
            Any: K线数据或None
        """
        try:
            # 构建查询参数
            params = {
                "name": name,
                "type": type,
                "spell": spell
            }

            # 构建完整URL
            url = f"{MarketService.BASE_URL}?{urlencode(params)}"

            logger.info(f"请求市场行情API: {url}")

            # 发送POST请求
            async with httpx.AsyncClient(timeout=30.0, verify=False) as client:
                response = await client.post(url)
                response.raise_for_status()

                # 尝试解析JSON
                try:
                    data = response.json()
                except Exception:
                    data = response.text

                logger.info(f"市场行情API响应状态: {response.status_code}, type={type}")
                return data

        except Exception as e:
            logger.error(f"获取type={type}数据失败: {e}")
            return None

    @staticmethod
    async def get_all_market_klines(name: str, spell: str) -> Dict[str, Any]:
        """
        并发获取所有类型的市场K线数据（日线、周线、月线）
        使用缓存机制，缓存过期时间为第二天凌晨0点

        Args:
            name: 商品名称
            spell: 拼音

        Returns:
            Dict: 包含所有类型数据的响应
        """
        try:
            # 生成缓存key
            cache_key = f"market_kline:{name}:{spell}"

            # 尝试从缓存获取数据
            cached_data = cache_manager.get(cache_key)
            if cached_data is not None:
                logger.info(f"从缓存返回数据: {cache_key}")
                return {
                    "success": True,
                    "data": cached_data,
                    "message": "Success (from cache)"
                }

            # 缓存未命中，并发请求三种类型的数据
            logger.info(f"缓存未命中，请求API: {cache_key}")
            daily_task = MarketService._fetch_single_kline(name, 1, spell)
            weekly_task = MarketService._fetch_single_kline(name, 2, spell)
            monthly_task = MarketService._fetch_single_kline(name, 3, spell)

            # 等待所有请求完成
            daily_data, weekly_data, monthly_data = await asyncio.gather(
                daily_task, weekly_task, monthly_task
            )

            # 构建响应数据
            response_data = {
                "daily": daily_data,
                "weekly": weekly_data,
                "monthly": monthly_data
            }

            # 存入缓存（过期时间自动设置为第二天凌晨0点）
            cache_manager.set(cache_key, response_data)

            return {
                "success": True,
                "data": response_data,
                "message": "Success"
            }

        except Exception as e:
            logger.error(f"获取市场行情数据失败: {e}")
            return {
                "success": False,
                "data": None,
                "message": f"Error: {str(e)}"
            }
