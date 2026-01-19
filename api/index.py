"""
Vercel serverless function entry point
This adapts the Flask app for Vercel's serverless environment
"""
from app import app

# Vercel expects a handler function
def handler(request):
    return app(request.environ, request.start_response)

# For Vercel Python runtime
def wsgi_handler(request):
    return app
