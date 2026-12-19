# Makefile for The Craft of Olympiad Mathematics
LATEXMK = latexmk -lualatex -interaction=nonstopmode -halt-on-error

.PHONY: sample textbook solutions clean

sample:
	$(LATEXMK) sample.tex

textbook:
	$(LATEXMK) main.tex

solutions:
	$(LATEXMK) solutions-manual.tex

clean:
	latexmk -C sample.tex main.tex solutions-manual.tex
	rm -f *.idx *.ind *.ilg *.bbl *.bcf *.blg *.run.xml *.xdv *.fls *.fdb_latexmk *.toc *.out *.aux *.log
