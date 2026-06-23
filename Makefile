.PHONY: all extract translate

all: extract translate

extract:
	uv run extract.py < en.lproj/ProPresenter.strings > original.tsv

translate:
	uv run gen_translate.py < translate.tsv > zh-Hant.lproj/ProPresenter.strings