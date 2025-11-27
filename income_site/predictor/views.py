from django.shortcuts import render
from .forms import IncomeForm
import requests

FLASK_URL = "http://127.0.0.1:5001/predict"  # our Flask microservice

def predict_income(request):
    prediction = None
    probability = None
    error = None

    if request.method == "POST":
        form = IncomeForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data

            # Map form fields -> exact names expected by model
            payload = {
                "age": cd["age"],
                "workclass": cd["workclass"],
                "fnlwgt": cd["fnlwgt"],
                "education": cd["education"],
                "educational-num": cd["educational_num"],
                "marital-status": cd["marital_status"],
                "occupation": cd["occupation"],
                "relationship": cd["relationship"],
                "race": cd["race"],
                "gender": cd["gender"],
                "capital-gain": cd["capital_gain"],
                "capital-loss": cd["capital_loss"],
                "hours-per-week": cd["hours_per_week"],
                "native-country": cd["native_country"],
            }

            try:
                res = requests.post(FLASK_URL, json=payload, timeout=5)
                if res.status_code == 200:
                    data = res.json()
                    prediction = data.get("prediction")
                    probability = data.get("probability_high_income")
                else:
                    error = f"Flask API error: {res.status_code} - {res.text}"
            except Exception as e:
                error = str(e)
    else:
        form = IncomeForm()

    context = {
        "form": form,
        "prediction": prediction,
        "probability": probability,
        "error": error,
    }
    return render(request, "predictor/predict_form.html", context)
