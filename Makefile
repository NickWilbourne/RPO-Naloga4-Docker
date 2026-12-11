
SRC=$(wildcard *.py)

all: build
	docker run -p 5000:5000 meme-generator

build: $(SRC)
	docker build -t meme-generator .

run:
	docker run -p 5000:5000 meme-generator
