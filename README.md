# Delivery service

The function `calculate_fee(kind, quantity)` in fee.py multiplies the number of parcels by the price per parcel. Standard costs Rs. 100, priority costs Rs. 150 and express costs Rs. 200.

For example, `calculate_fee("priority", 2)` returns 300. Use a lowercase delivery type and a whole number of at least 1. A bad input raises `ValueError`.

## Run in Python 3.12

Open a terminal in this folder.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
python -m coverage run -m unittest discover -v
python -m coverage report -m fee.py
git log --graph --oneline --all
python app.py
```

## Test in Postman

Import Delivery.postman_collection.json. Start with an empty list and send the four requests in order. Keep the same server running. It stores quotes in memory, so a restart clears the list.

- POST http://127.0.0.1:5000/quotes with the header `X-API-Key: demo123` and the JSON body `{"kind":"express","quantity":2}` returns 201 and a fee of 400.
- GET http://127.0.0.1:5000/quotes returns 200 and the saved quotes.
- A quantity of 0 returns 400.
- A missing or incorrect key returns 401.

The public demo key is for this local exercise only.

## Notebook

Upload Delivery_Service.ipynb to Google Colab and run the cells in order in a fresh session. It writes the files, tests the fee and checks the API with the Flask test client.

[Open the notebook in Google Colab](https://colab.research.google.com/github/Hammad-Solutions/LabFinal/blob/main/Delivery_Service.ipynb)

[View the automated test runs](https://github.com/Hammad-Solutions/LabFinal/actions/workflows/tests.yml)
