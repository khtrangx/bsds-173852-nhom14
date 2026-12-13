.PHONY: setup all clean
setup:
	python -m pip install -r requirements.txt
all:
	python run_all.py
clean:
	rm -f reports/tables/0*.csv reports/figures/*.png data/processed/du_lieu_mo_hinh_2012.csv
