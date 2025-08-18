FROM python:3.9-slim

RUN apt-get update && apt-get install -y git 

WORKDIR /app

RUN git clone https://github.com/isismd/atividade-redes.git .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

CMD ["sh", "-c", "python setup_database.py && python app.py"]