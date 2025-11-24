import logging






logging.basicConfig(level=logging.INFO, filename='automated_review_analysis.log', filemode='w', format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

file_path = "src/data/Womens Clothing E-Commerce Reviews.csv"


