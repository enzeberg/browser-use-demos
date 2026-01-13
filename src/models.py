from pydantic import BaseModel
from typing import List


# TAMU 薪资数据模型
class SalaryData(BaseModel):
    major: str
    degree_level: str
    salaries_reported: str
    avg: str
    max: str
    min: str
    st_dev: str
    p25: str
    median: str
    p75: str


class SalaryTableResult(BaseModel):
    rows: List[SalaryData]


# Princeton 就业数据模型
class PrincetonEmploymentData(BaseModel):
    category: str  # e.g., "Employment Sector", "Top Employers", etc.
    value: str  # The corresponding value or percentage


class PrincetonEmploymentResult(BaseModel):
    rows: List[PrincetonEmploymentData]
