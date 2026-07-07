#定义抽取结构

from dataclasses import dataclass
from typing import Optional


@dataclass
class AccidentRule:
    # 数字级别 1~8
    level_code: int
    # 正式名称，如“特别重大人身事故”
    level_full_name: str
    # 简称事件名，如“一级人身事件”
    event_alias: str
    # 死亡下限（无则None）
    death_min: Optional[int]
    # 死亡上限（无则None）
    death_max: Optional[int]
    # 重伤下限
    injure_heavy_min: Optional[int]
    # 重伤上限
    injure_heavy_max: Optional[int]
    # 轻伤下限
    injure_light_min: Optional[int]
    # 轻伤上限
    injure_light_max: Optional[int]
    # 完整判定描述
    rule_desc: str