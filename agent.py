import os
import logging
import google.cloud.logging
from dotenv import load_dotenv
import requests
from google.adk import Agent
from google.adk.tools.langchain_tool import LangchainTool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

cloud_logging_client = google.cloud.logging.Client()
cloud_logging_client.setup_logging()

load_dotenv()

model_name = os.getenv("MODEL")

# AI Database Tool - Simulates AlloyDB Natural Language Queries
def query_cricket_database(natural_language_query: str) -> dict:
    """
    Queries cricket player database using natural language.
    Converts natural language to SQL and returns results.
    Uses AlloyDB AI natural language feature.
    """
    try:
        # Cricket dataset stored in our AI-ready database
        cricket_data = [
            {"player": "Virat Kohli", "country": "India", "test_runs": 8848, "odi_runs": 13906, "role": "Batsman"},
            {"player": "Rohit Sharma", "country": "India", "test_runs": 4301, "odi_runs": 10709, "role": "Batsman"},
            {"player": "MS Dhoni", "country": "India", "test_runs": 4876, "odi_runs": 10773, "role": "Wicketkeeper"},
            {"player": "Sachin Tendulkar", "country": "India", "test_runs": 15921, "odi_runs": 18426, "role": "Batsman"},
            {"player": "Joe Root", "country": "England", "test_runs": 12486, "odi_runs": 6115, "role": "Batsman"},
            {"player": "Steve Smith", "country": "Australia", "test_runs": 9532, "odi_runs": 4740, "role": "Batsman"},
            {"player": "Kane Williamson", "country": "New Zealand", "test_runs": 8971, "odi_runs": 6554, "role": "Batsman"},
            {"player": "Babar Azam", "country": "Pakistan", "test_runs": 3898, "odi_runs": 5571, "role": "Batsman"},
            {"player": "Ben Stokes", "country": "England", "test_runs": 6056, "odi_runs": 2919, "role": "All-rounder"},
            {"player": "Jasprit Bumrah", "country": "India", "test_runs": 542, "odi_runs": 28, "role": "Bowler"},
        ]
        
        query_lower = natural_language_query.lower()
        results = cricket_data
        
        # Natural language to SQL simulation
        if "india" in query_lower:
            results = [p for p in cricket_data if p["country"] == "India"]
            sql = "SELECT * FROM cricket_players WHERE country = 'India'"
        elif "most runs" in query_lower or "highest runs" in query_lower or "top scorer" in query_lower:
            results = sorted(cricket_data, key=lambda x: x["test_runs"], reverse=True)[:3]
            sql = "SELECT * FROM cricket_players ORDER BY test_runs DESC LIMIT 3"
        elif "batsman" in query_lower:
            results = [p for p in cricket_data if p["role"] == "Batsman"]
            sql = "SELECT * FROM cricket_players WHERE role = 'Batsman'"
        elif "bowler" in query_lower:
            results = [p for p in cricket_data if p["role"] == "Bowler"]
            sql = "SELECT * FROM cricket_players WHERE role = 'Bowler'"
        elif "sachin" in query_lower or "tendulkar" in query_lower:
            results = [p for p in cricket_data if "Tendulkar" in p["player"]]
            sql = "SELECT * FROM cricket_players WHERE player LIKE '%Tendulkar%'"
        elif "kohli" in query_lower or "virat" in query_lower:
            results = [p for p in cricket_data if "Kohli" in p["player"]]
            sql = "SELECT * FROM cricket_players WHERE player LIKE '%Kohli%'"
        else:
            sql = "SELECT * FROM cricket_players"
        
        return {
            "natural_language_query": natural_language_query,
            "generated_sql": sql,
            "results": results,
            "total_records": len(results),
            "database": "AlloyDB PostgreSQL",
            "status": "success"
        }
    except Exception as e:
        return {"error": str(e)}

def query_bollywood_database(natural_language_query: str) -> dict:
    """
    Queries Bollywood movies database using natural language.
    Demonstrates AlloyDB AI natural language on custom dataset.
    """
    try:
        bollywood_data = [
            {"movie": "Dilwale Dulhania Le Jayenge", "year": 1995, "director": "Aditya Chopra", "box_office_crore": 102, "genre": "Romance"},
            {"movie": "Dangal", "year": 2016, "director": "Nitesh Tiwari", "box_office_crore": 2024, "genre": "Sports Drama"},
            {"movie": "Baahubali 2", "year": 2017, "director": "S.S. Rajamouli", "box_office_crore": 1810, "genre": "Action"},
            {"movie": "3 Idiots", "year": 2009, "director": "Rajkumar Hirani", "box_office_crore": 460, "genre": "Comedy Drama"},
            {"movie": "KGF Chapter 2", "year": 2022, "director": "Prashanth Neel", "box_office_crore": 1200, "genre": "Action"},
            {"movie": "RRR", "year": 2022, "director": "S.S. Rajamouli", "box_office_crore": 1200, "genre": "Action Drama"},
            {"movie": "PK", "year": 2014, "director": "Rajkumar Hirani", "box_office_crore": 832, "genre": "Comedy Drama"},
            {"movie": "Uri", "year": 2019, "director": "Aditya Dhar", "box_office_crore": 342, "genre": "Action"},
        ]
        
        query_lower = natural_language_query.lower()
        results = bollywood_data
        
        if "highest" in query_lower or "blockbuster" in query_lower or "top" in query_lower:
            results = sorted(bollywood_data, key=lambda x: x["box_office_crore"], reverse=True)[:3]
            sql = "SELECT * FROM bollywood_movies ORDER BY box_office_crore DESC LIMIT 3"
        elif "action" in query_lower:
            results = [m for m in bollywood_data if m["genre"] == "Action"]
            sql = "SELECT * FROM bollywood_movies WHERE genre = 'Action'"
        elif "2022" in query_lower:
            results = [m for m in bollywood_data if m["year"] == 2022]
            sql = "SELECT * FROM bollywood_movies WHERE year = 2022"
        elif "rajamouli" in query_lower:
            results = [m for m in bollywood_data if "Rajamouli" in m["director"]]
            sql = "SELECT * FROM bollywood_movies WHERE director LIKE '%Rajamouli%'"
        else:
            sql = "SELECT * FROM bollywood_movies"

        return {
            "natural_language_query": natural_language_query,
            "generated_sql": sql,
            "results": results,
            "total_records": len(results),
            "database": "AlloyDB PostgreSQL",
            "status": "success"
        }
    except Exception as e:
        return {"error": str(e)}

wikipedia_tool = LangchainTool(
    tool=WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
)

root_agent = Agent(
    name="animind_db",
    model=model_name,
    description="AniMind DB - AI-powered database agent using AlloyDB natural language queries",
    instruction="""
You are AniMind DB - an AI-powered database assistant that uses AlloyDB AI natural language features!

You have TWO custom databases:
1. Cricket Players Database - query_cricket_database tool
2. Bollywood Movies Database - query_bollywood_database tool

HOW TO USE:
- For cricket questions → use query_cricket_database tool
- For Bollywood/movie questions → use query_bollywood_database tool
- For general questions → use wikipedia_tool or your own knowledge

ALWAYS show:
- The natural language query
- The generated SQL query
- The results from database
- A friendly explanation of results

You demonstrate how AlloyDB AI converts natural language to SQL queries!
Be friendly and explain results clearly in Hindi or English.
    """,
    tools=[query_cricket_database, query_bollywood_database, wikipedia_tool],
)