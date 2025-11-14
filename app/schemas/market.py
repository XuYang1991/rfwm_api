"""
市场行情数据模型
"""
from pydantic import BaseModel, Field
from typing import Optional, Any, Dict


class MarketKLineRequest(BaseModel):
    """市场K线请求模型"""
    name: str = Field(..., description="商品名称", example="1#钨条")
    spell: str = Field(..., description="商品拼音", example="wutiao")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "1#钨条",
                "spell": "wutiao"
            }
        }


class MarketKLineData(BaseModel):
    """K线数据"""
    daily: Optional[Any] = Field(None, description="日线图数据 (type=1)")
    weekly: Optional[Any] = Field(None, description="周线图数据 (type=2)")
    monthly: Optional[Any] = Field(None, description="月线图数据 (type=3)")


class MarketKLineResponse(BaseModel):
    """市场K线响应模型"""
    success: bool = Field(..., description="请求是否成功")
    data: Optional[MarketKLineData] = Field(None, description="返回的数据，包含日线、周线、月线")
    message: Optional[str] = Field(None, description="消息")

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "data": {
                    "daily": {},
                    "weekly": {},
                    "monthly": {}
                },
                "message": "Success"
            }
        }
