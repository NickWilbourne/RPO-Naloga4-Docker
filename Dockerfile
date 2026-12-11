FROM  python:3.15-slim
    
RUN   mkdir  /var/flasksite

COPY  .  /var/flasksite/

WORKDIR  /var/flasksite/

RUN  pip3 install  -r requirements.txt 
RUN apt-get update && apt-get install -y --no-install-recommends file xxd \
    && rm -rf /var/lib/apt/lists/*

EXPOSE 5000

ENTRYPOINT [ "python3" ]

CMD [ "app.py" ]
