install:
	pip install -r requirements
run:
	python3 -m pacman config.json
debug:
	python3 -m pdb pacman config.json
