"""
缓存管理器
"""
from typing import Optional, Any, Dict
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class CacheManager:
    """内存缓存管理器"""

    def __init__(self):
        self._cache: Dict[str, Dict[str, Any]] = {}

    @staticmethod
    def get_next_midnight() -> datetime:
        """
        获取下一个凌晨0点的时间

        Returns:
            datetime: 下一个凌晨0点的时间
        """
        now = datetime.now()
        # 计算明天的日期
        tomorrow = now.date() + timedelta(days=1)
        # 设置为凌晨0点
        next_midnight = datetime.combine(tomorrow, datetime.min.time())
        return next_midnight

    def _is_expired(self, expire_time: datetime) -> bool:
        """
        检查缓存是否过期

        Args:
            expire_time: 过期时间

        Returns:
            bool: 是否过期
        """
        return datetime.now() >= expire_time

    def get(self, key: str) -> Optional[Any]:
        """
        获取缓存数据

        Args:
            key: 缓存键

        Returns:
            Optional[Any]: 缓存的数据，如果不存在或已过期则返回None
        """
        if key not in self._cache:
            logger.debug(f"缓存未命中: {key}")
            return None

        cache_entry = self._cache[key]
        expire_time = cache_entry.get("expire_time")

        # 检查是否过期
        if self._is_expired(expire_time):
            logger.info(f"缓存已过期，删除: {key}")
            del self._cache[key]
            return None

        logger.info(f"缓存命中: {key}, 过期时间: {expire_time}")
        return cache_entry.get("data")

    def set(self, key: str, value: Any) -> None:
        """
        设置缓存数据，过期时间自动设置为第二天凌晨0点

        Args:
            key: 缓存键
            value: 缓存值
        """
        expire_time = self.get_next_midnight()
        self._cache[key] = {
            "data": value,
            "expire_time": expire_time,
            "created_at": datetime.now()
        }
        logger.info(f"缓存已设置: {key}, 过期时间: {expire_time}")

    def clear(self) -> None:
        """清空所有缓存"""
        self._cache.clear()
        logger.info("所有缓存已清空")

    def get_cache_info(self) -> Dict[str, Any]:
        """
        获取缓存信息

        Returns:
            Dict: 缓存统计信息
        """
        valid_count = 0
        expired_count = 0

        for key, entry in self._cache.items():
            if self._is_expired(entry.get("expire_time")):
                expired_count += 1
            else:
                valid_count += 1

        return {
            "total_keys": len(self._cache),
            "valid_keys": valid_count,
            "expired_keys": expired_count
        }


# 全局缓存实例
cache_manager = CacheManager()
