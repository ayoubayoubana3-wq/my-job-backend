"""Utility functions"""

def format_error_response(error_code: str, message: str):
    """Format error response"""
    return {
        "error": error_code,
        "message": message,
    }

def format_success_response(data: dict, message: str = "Success"):
    """Format success response"""
    return {
        "status": "success",
        "message": message,
        "data": data,
    }
