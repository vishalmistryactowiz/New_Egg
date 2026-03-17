from parser import read_data, parser
from db_config import insert_into_db,create_table

def main():
    file_path = "Computer parts, laptops, electronics, and more - Newegg United States.html"
    table_name = "category_details"
    data = read_data(file_path)
    abstract_data = parser(data)
    # write_data(abstract_data)
    create_table(table_name,abstract_data)
    insert_into_db(table_name,abstract_data)

if __name__ == "__main__":
    main()