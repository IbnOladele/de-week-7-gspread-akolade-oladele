from pathlib import Path
import json
import os

from gspread import Spreadsheet
from typing import Any, None
import gspread
import pandas as pd
from gspread.urls import SPREADSHEET_URL
from gspread_dataframe import get_as_dataframe, set_with_dataframe

from config import logger

from dotenv import load_dotenv, dotenv_values

load_dotenv()
file_path = "data/Womens Clothing E-Commerce Reviews.csv"

def get_data(file_path) -> pd.DataFrame:
    """
      Load data from a CSV file into a pandas DataFrame.

      :param file_path: Path to the CSV file.
      :return: pandas DataFrame with loaded data.
      :raises FileNotFoundError: If the CSV path is invalid.
      :raises pd.errors.EmptyDataError: If the file is empty.
      :raises pd.errors.ParserError: If the CSV is malformed.
      :raises Exception: For any unexpected error.
      """
    logger.info(f"Attempting to load data from: {file_path}")

    try:
        df = pd.read_csv(file_path)
        loaded_df = pd.DataFrame(df)

        logger.info(f"Successfully loaded data from {file_path}")
        return loaded_df

    except FileNotFoundError as e:
        logger.error(f"File not found: {file_path} — {e}")
        raise

    except pd.errors.EmptyDataError as e:
        logger.error(f"CSV file is empty: {file_path} — {e}")
        raise

    except pd.errors.ParserError as e:
        logger.error(f"Error parsing CSV file: {file_path} — {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error while reading {file_path}: {e}")
        raise
df = get_data(file_path)

def filter_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    A function filters for the first twenty rows of a DataFrame.

    :param df:
    :return:
    """
    logger.info(f"Attempting to filter DataFrame rows: {df.shape[0]} <UNK>")
    try:
        df_edited = df.iloc[:200]

        logger.info(f"Successfully filtered DataFrame rows: {df_edited.shape[0]} <UNK>")
        return df_edited

    except IndexError as e:
        logger.error(f"Index error while filtering DataFrame rows: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error while filtering DataFrame rows: {e}")
        raise


filtered_df = filter_data(df)


class Gspread:
    """
    A class that handles all Gspread interactions
    """
    def __init__(self):
        self.SERVICE_ACCOUNT_CREDENTIALS = os.getenv("GSPREAD_API_KEY")
        self.SPREADSHEET_URL = "1Z2jPh2p02AsTXJ0Yc6YYXJ8Ul288sSCYMyaNFCaaeiI"
        self.NEW_WORKSHEET_NAME_1 = "Raw Data Sheet"
        self.NEW_WORKSHEET_NAME_2 = "Processed Sheet"

    def authenticate_gspread(self)-> None:
        try:
            auth = gspread.service_account(filename=self.SERVICE_ACCOUNT_CREDENTIALS)
            logger.info("Authentication successful")
            auth.open_by_key(SPREADSHEET_URL)
            logger.info("Spreadsheet Opened successfully")

        except Exception as e:
            logger.error(f"Authentication failed: {e}")
            raise


    def create_raw_sheet(self):
        try:
            logger.info("Creating raw data sheet")
            raw_sheet = self.auth.add_worksheet(title=self.NEW_WORKSHEET_NAME_1)
            logger.info(f"Created raw data sheet {self.NEW_WORKSHEET_NAME_1}")
        except Exception as e:
            logger.error(f"Error creating raw data sheet: {e}")
            raise
        return raw_sheet

    def populate_raw_sheet(self, raw_sheet: gspread.Worksheet, df: pd.DataFrame)-> gspread.Worksheet:
        worksheet = raw_sheet
        dataframe = df
        try:
            logger.info("clearing raw data sheet")
            worksheet.clear()
            logger.info("populating raw data sheet")
            worksheet.update([dataframe.columns.values.tolist()] + dataframe.values.tolist())
            logger.info("Raw data sheet populated")

        except Exception as e:
            logger.error(f"Error populating raw data sheet: {e}")
            raise


    def populate_final_sheet(self, df: pd.DataFrame)-> gspread.Worksheet:
        try:
            dataframe = df
            logger.info("Creating final data sheet")
            final_sheet = self.auth.add_worksheet(title=self.NEW_WORKSHEET_NAME_2)
            logger.info(f"Created final data sheet {self.NEW_WORKSHEET_NAME_2}")
            logger.info(f"populating final data sheet")
            set_with_dataframe(final_sheet, dataframe)
            # final_sheet.update([dataframe.columns.values.tolist()] + dataframe.values.tolist())
            logger.info(f"Final data sheet populated")

        except Exception as e:
            logger.error(f"Error populating final data sheet: {e}")





gs = Gspread()
gs.authenticate_gspread()
# print(filter_data(df))

# print(get_data(file_path))

# print(os.path.exists("data/Womens Clothing E-Commerce Reviews.csv"))
# print("WORKING DIR:", os.getcwd())