"""
Utils module for common helper functions and utilities.
"""

import json
from typing import Any, Dict, List


def json_encoder(obj: Any) -> str:
    """
    Custom JSON encoder for complex objects.
    
    Args:
        obj: Object to encode
        
    Returns:
        JSON string
    """
    if isinstance(obj, (list, dict)):
        return json.dumps(obj, default=str)
    return json.dumps({"value": obj})


def parse_json_safe(json_str: str, default: Any = None) -> Any:
    """
    Safely parse JSON string.
    
    Args:
        json_str: JSON string to parse
        default: Default value if parsing fails
        
    Returns:
        Parsed JSON object or default value
    """
    try:
        return json.loads(json_str)
    except (json.JSONDecodeError, TypeError):
        return default


def format_skill_level(score: float) -> Dict[str, Any]:
    """
    Format skill level with description.
    
    Args:
        score: Skill score (0-100)
        
    Returns:
        Dictionary with level and description
    """
    if score < 40:
        return {
            "level": "Beginner",
            "description": "Foundational knowledge with basic understanding",
            "color": "red"
        }
    elif score < 70:
        return {
            "level": "Intermediate",
            "description": "Practical application skills and problem-solving",
            "color": "yellow"
        }
    else:
        return {
            "level": "Advanced",
            "description": "Expert-level mastery and specialization",
            "color": "green"
        }


def calculate_learning_hours(total_items: int, avg_hours_per_item: float = 1.5) -> float:
    """
    Calculate estimated learning hours for a learning path.
    
    Args:
        total_items: Number of items in the path
        avg_hours_per_item: Average hours per item (default: 1.5)
        
    Returns:
        Estimated total hours
    """
    return total_items * avg_hours_per_item
