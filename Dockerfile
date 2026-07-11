FROM python:3.9-slim
WORKDIR /app
COPY gacha_calc.py .
CMD ["python", "-c", "print('Calculadora Gacha lista para integrarse.')"]
