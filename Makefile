
SRC=$(wildcard *.py)

build: $(SRC)
	docker build -t meme-generator .

reload: build
	docker run -p 5000:5000 meme-generator

run:
	docker run -p 5000:5000 meme-generator
