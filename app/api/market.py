"""
市场行情API
"""
from fastapi import APIRouter, HTTPException
from app.schemas.market import MarketKLineRequest, MarketKLineResponse
from app.services.market_service import MarketService
from app.core.cache import cache_manager
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/market/kline", response_model=MarketKLineResponse)
async def get_market_kline(request: MarketKLineRequest):
    """
    获取市场K线数据（一次返回日线、周线、月线全部数据）

    此端点代理请求到 https://www.ebaiyin.com/Ajax/GetMarketKLineList
    并发获取三种类型的数据，提高响应速度

    使用缓存机制，缓存过期时间为第二天凌晨0点

    请求参数:
    - **name**: 商品名称（例如：1#钨条）
    - **spell**: 商品拼音（例如：wutiao）

    响应数据包含:
    - **daily**: 日线图数据 (type=1)
    - **weekly**: 周线图数据 (type=2)
    - **monthly**: 月线图数据 (type=3)
    """
    logger.info(f"收到市场行情请求: name={request.name}, spell={request.spell}")

    result = await MarketService.get_all_market_klines(
        name=request.name,
        spell=request.spell
    )

    if not result["success"]:
        logger.error(f"市场行情请求失败: {result['message']}")
        raise HTTPException(status_code=500, detail=result["message"])

    return result


@router.get("/market/kline")
async def get_market_kline_get(
    name: str = "1#钨条",
    spell: str = "wutiao"
):
    """
    获取市场K线数据（GET方法，一次返回日线、周线、月线全部数据）

    使用缓存机制，缓存过期时间为第二天凌晨0点

    查询参数:
    - **name**: 商品名称（例如：1#钨条）
    - **spell**: 商品拼音（例如：wutiao）

    响应数据包含:
    - **daily**: 日线图数据 (type=1)
    - **weekly**: 周线图数据 (type=2)
    - **monthly**: 月线图数据 (type=3)
    """
    logger.info(f"收到市场行情GET请求: name={name}, spell={spell}")

    result = await MarketService.get_all_market_klines(
        name=name,
        spell=spell
    )

    if not result["success"]:
        logger.error(f"市场行情请求失败: {result['message']}")
        raise HTTPException(status_code=500, detail=result["message"])

    return result


@router.get("/market/cache/info")
async def get_cache_info():
    """
    获取缓存信息

    返回当前缓存的统计信息，包括：
    - **total_keys**: 缓存总数
    - **valid_keys**: 有效缓存数
    - **expired_keys**: 已过期缓存数
    - **next_midnight**: 下次过期时间（第二天凌晨0点）
    """
    info = cache_manager.get_cache_info()
    info["next_midnight"] = cache_manager.get_next_midnight().isoformat()
    return info


@router.delete("/market/cache/clear")
async def clear_cache():
    """
    清空所有缓存

    强制清空所有市场行情数据的缓存
    """
    cache_manager.clear()
    return {
        "success": True,
        "message": "所有缓存已清空"
    }
