import time
import asyncio
import requests
import sqlite3
import logging
from pathlib import Path
from api_client import fetch_weather
from transform import transform_weather
from database import create_table, save_weather
from config import CITIES

LOG_PATH = Path(__file__).resolve().parent/ "pipeline.log"
logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(name)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_PATH, encoding="utf-8"),
        logging.StreamHandler()
        ] 
            )

logger = logging.getLogger(__name__)


async def process_city(city, coordinate):

    try:
        logger.info("processing %s", city)

        latitude , longitude = coordinate

        raw_data = await asyncio.to_thread(
            fetch_weather,
            latitude,
            longitude
        )

        processed_data = transform_weather(
            raw_data, city
        )

        save_weather(processed_data)
    
        logger.info("%s: processed successfully", city)

        return True

    except requests.exceptions.JSONDecodeError:
        logger.exception("%s: invalid JSON response",city)

    except requests.exceptions.RequestException:

        logger.exception("%s: API error",city)

    except(KeyError, TypeError, ValueError):

        logger.exception("%s: Transformation error",city)

    except sqlite3.Error:
        logger.exception("%s: database error",city)

    return False



        

async def main():
    start_time = time.perf_counter()
   
    try:
        create_table()
        logger.info("database initialized successfully")

    except sqlite3.Error:
        logger.exception("database initialization failed")
       
        return 1  


    tasks = [
        process_city(city, coordinates)
        for city, coordinates in CITIES.items()
   
    ]    
    

    result = await asyncio.gather(*tasks)

    successful = sum(result)

    failed = len(result) - successful

    

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    logger.info(
        "pipeline completed: Total= %s , successful= %s, Failed = %s",
        len(CITIES), successful, failed
    )
    
    logger.info(
        "Execute time: %.2f seconds",
        execution_time
    )
    return 1 if failed else 0

       
if __name__ == "__main__":

    raise SystemExit(asyncio.run(main()))        