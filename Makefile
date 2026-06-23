.PHONY: all

all:
	uv run extract.py < en.lproj/ProPresenter.strings > original.tsv