FROM python:latest

WORKDIR /var/www

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY ./app /var/www/app

EXPOSE 8000

ENTRYPOINT [ "python", "app/manage.py", "runserver", "0.0.0.0:8000" ]