"""
Pydantic API Schemas for Requests and Responses
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Literal

class PantryItemCreate(BaseModel):
    ingredient_name: str = Field(..., min_length=1, max_length=100)
    quantity: float = Field(..., ge=0, le=100000)
    unit: str = Field(..., min_length=1, max_length=20)
    days_to_expiry: int = Field(..., ge=0, le=3650)
    expiry_date: Optional[str] = None
    estimated_unit_cost: float = Field(0.01, ge=0, le=10000)
    category: str = Field("General", max_length=100)
    perishability_hazard: float = Field(3.0, ge=0, le=100)
    image_url: Optional[str] = None

class PantryItemUpdate(BaseModel):
    quantity: Optional[float] = Field(None, ge=0, le=100000)
    days_to_expiry: Optional[int] = Field(None, ge=0, le=3650)
    expiry_date: Optional[str] = None
    estimated_unit_cost: Optional[float] = Field(None, ge=0, le=10000)
    image_url: Optional[str] = None

class PantryItemResponse(PantryItemCreate):
    id: int

class OptimizeRequest(BaseModel):
    algorithm: Literal["parallel", "sequential"] = "parallel" # "parallel" or "sequential"
    num_threads: int = Field(4, ge=1, le=32)
    dataset_tier: Literal["small", "medium", "large"] = "medium" # "small", "medium", "large"
    population_size: int = Field(100, ge=16, le=10000)
    generations: int = Field(100, ge=1, le=10000)
    random_seed: int = Field(42, ge=0, le=2147483647)
    target_calories: float = Field(2000.0, gt=0, le=10000)
    target_protein: float = Field(130.0, gt=0, le=10000)
    target_carbs: float = Field(220.0, gt=0, le=10000)
    target_fat: float = Field(65.0, gt=0, le=10000)
    required_dietary_tags: List[str] = Field(default_factory=list, max_length=20)

class RecipeRecommendation(BaseModel):
    slot: str # "Breakfast", "Lunch", "Dinner", "Snack"
    recipe_id: int
    recipe_name: str
    calories: float
    protein_g: float
    carbohydrates_g: float
    fat_g: float
    prep_time_min: int
    cook_time_min: Optional[int] = 15
    estimated_cost_usd: float
    estimated_cost_inr: Optional[float] = None
    dietary_tags: List[str]
    ingredients_used_from_pantry: List[str]
    missing_ingredients_to_buy: List[str] = []
    optional_suggestions: Optional[List[str]] = []
    instructions: Optional[List[str]] = []
    chef_tips: Optional[str] = None
    image_url: Optional[str] = None


class OptimizationResponse(BaseModel):
    algorithm: str
    num_threads: int
    execution_time_ms: float
    best_fitness: float
    nutrition_satisfaction_percent: float
    expiry_utilization_percent: float
    out_of_pocket_cost_usd: float
    out_of_pocket_cost_inr: Optional[float] = None
    expiring_items_rescued_count: int
    macro_totals: dict
    recommendations: List[RecipeRecommendation]

class SimulatePantryChangeRequest(BaseModel):
    action: str # "consume", "add", "spoil_warning", "reset"
    ingredient_name: Optional[str] = None
    quantity_delta: Optional[float] = Field(None, ge=0, le=100000)
    days_to_expiry: Optional[int] = Field(None, ge=0, le=3650)
