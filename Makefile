.PHONY: run

YEAR ?= $(shell date +%Y)

run:
	@if [ -z "$(DAY)" ]; then echo "Error: DAY is required. Usage: make run YEAR=$(YEAR) DAY=1" >&2; exit 1; fi; \
	day=$$(printf "%02d" "$(DAY)"); \
	PYTHONPATH=. python events/$(YEAR)/day$$day.py
