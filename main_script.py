from typing import Dict,Iterator,TextIO,TypedDict
from contextlib import contextmanager
import logging
import os

class Employee(TypedDict):
    id: int
    name: str
    age: int
    salary: int

def setup_logger(log_file):
    logger = logging.getLogger("pipeline")
    logger.setLevel(logging.INFO)

    if logger.hasHandlers():
        logger.handlers.clear()
    
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    console_handler = logging.StreamHandler()
    file_handler = logging.FileHandler(log_file,mode="w")
    
    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

@contextmanager
def open_file(path:str, mode:str) -> Iterator[TextIO]:
    logger = logging.getLogger("pipeline")
    f = open(path,mode)
    logger.info(f"Opened file: {path}")
    try:
        yield f
    finally:
        f.close()
        logger.info(f"Closed file: {path}")

def read_data(path:str) -> Iterator[Dict[str,str]]:
    """Reads CSV files and yields rows as dictionary Iterables"""
    with open_file(path,"r") as f:
        headers = next(f).strip().split(",")
    
        for line in f:
            values = line.strip().split(",")
            yield(dict(zip(headers,values)))

def clean_data(rows: Iterator[Dict[str,str]]) -> Iterator[Employee]:
    logger = logging.getLogger("pipeline")
    valid = 0
    invalid = 0
    
    for row in rows:
        try:
            name = row["name"].strip()
            if not name:
                raise ValueError("Name connot be null")
            valid += 1
            yield {
                "id": int(row["id"]),
                "name": name,
                "age": int(row["age"]),
                "salary": int(row["salary"])
            }
        except Exception:
            invalid += 1
            logger.warning(f"Skipping invalid row - {row}")
    
    logger.info(f"Total rows processed: {valid + invalid}")
    logger.info(f"Valid rows: {valid}")
    logger.info(f"Invalid rows: {invalid}")
    logger.info(f"Success rate: {valid / (valid + invalid):.2f}")

def filter_data(rows: Iterator[Employee]) -> Iterator[Employee]:
    for row in rows:
        if (row["salary"] > 55000) and (row["age"] > 30):
            yield row

def save_data(rows: Iterator[Employee], path: str) -> None:
    with open_file(path,"w")as f:
        f.write("id,name,age,salary\n")

        for row in rows:
            line = f"{row['id']},{row['name']},{row['age']},{row['salary']}\n"
            f.write(line)

def run_pipeline() -> None:
    root_dir = os.path.dirname(__file__)
    log_file = os.path.join(root_dir,"pipeline.log")

    logger = setup_logger(log_file)
    logger.info("Pipeline Started")

    input_file = os.path.join(root_dir,"input.csv")
    output_file = os.path.join(root_dir,"output.csv")

    data = read_data(input_file)
    cleaned_data = clean_data(data)
    filtered_data = filter_data(cleaned_data)
    save_data(filtered_data,output_file)

    logger.info("Pipeline is Completed")

if __name__ == "__main__":
    run_pipeline()